# Part 07 — Messaging, Real-time & Background Processing

> Goal: understand how `CashTrax.Recon` does work *off the HTTP request thread* — Azure Service Bus for
> durable cross-process job handoff, `IHostedService`/`BackgroundService` for long-running workers,
> `System.Threading.Channels` for in-process producer/consumer pipelines, and SignalR (plus raw WebSockets)
> for pushing live progress back to the browser. Learn each mechanism from first principles, see exactly
> where it lives in this repo, and understand why most of the worker pipeline is currently **commented out**.

← Back: [Part 06 — Architecture & Design Patterns](06-architecture-and-patterns.md) · Next: [Part 08 — Security, Config & Cross-cutting Concerns](08-security-config-crosscutting.md)

---

## 07.1 The problem: why you can't do everything in the request

A reconciliation run is *slow*. It reads two ledgers, builds a snapshot, calls an external AI-match API,
waits for a callback, finalizes, and builds an export. That can take minutes. An HTTP request that tried to
do all of it synchronously would:

- **Block a thread** for the whole duration (Part 03 §async) — a handful of concurrent recons could exhaust
  the thread pool and starve every other request.
- **Time out.** Browsers, load balancers, and Azure API Management all cap how long a request may stay open
  (typically 30–240 s). A 6-minute job will be killed mid-flight.
- **Lose work on a crash.** If the API process restarts halfway through, an in-memory job vanishes with no
  record and no retry.
- **Couple the caller to the worker.** The UI would have to stay connected and wait, and the matching logic
  would be welded to the web framework.

The fix is **asynchronous messaging**: the request does the tiny synchronous part (validate, create a job
record, drop a message on a queue) and returns *immediately*. A separate **worker** picks the message up and
does the slow part on its own time. When the worker finishes, it **pushes** the result back to the user's
browser over a live connection. That is the entire shape of this part.

---

## 07.2 Synchronous vs asynchronous communication

| | Synchronous (a normal method/HTTP call) | Asynchronous (a message on a queue) |
|---|---|---|
| Caller waits for the result? | Yes — blocks until the callee returns | No — "fire and forget"; result arrives later |
| Coupling | Caller needs the callee *up and reachable now* | Decoupled — worker can be down; message waits |
| Failure handling | Exception propagates to caller | Broker retries / dead-letters; caller already moved on |
| Load handling | A spike hits the callee directly | Queue **buffers** the spike (load leveling) |
| Good for | Reads, quick writes, request/response | Long jobs, spiky load, multi-step workflows |

> **`async`/`await` is *not* this.** Part 03 taught `async`/`await`, which is about not **blocking a thread**
> while waiting — it's still one process, one logical call, the caller still gets the answer back. *Messaging*
> is about handing work to a **different process entirely** and not waiting for an answer at all. A method can
> be `async` and still synchronous in this architectural sense. Keep the two meanings of "async" separate.

This repo uses **three** decoupling mechanisms, at three different scopes:

1. **Azure Service Bus** — durable, *cross-process* messaging (survives restarts, spans machines).
2. **`System.Threading.Channels`** — in-memory, *in-process* producer/consumer (fast, but lost on restart).
3. **SignalR / WebSockets** — *server → client* push, so the browser learns when the work is done.

---

## 07.3 The moving parts, at a glance

```
   Browser (Vue SPA)
      │  1. HTTP: "run recon"            ▲ 6. SignalR push: "AI Match in progress / done"
      ▼                                  │
 ┌──────────────────────────────────────────────────────────────────────┐
 │ CashTrax.Recon.Api  (one process, may be many instances)               │
 │                                                                        │
 │  Controller ──► IPublisher.Publish ──► [ Azure Service Bus queue ]     │  2. durable handoff
 │                                                │                       │
 │  BackgroundService workers (IHostedService) ◄──┘                       │  3. worker consumes
 │   ReconManagerService, StartActionService, AIMatchActionService …      │
 │        │   write to in-proc Channel<T>                                 │  4. in-proc pipeline
 │        ▼                                                               │
 │  ReconWorkflowManager (BackgroundService) ── state machine over        │
 │     Channel<ReconWorkflowModel> + Channel<ReconWorkflowModelResponse>  │  5. orchestrate steps
 │        │                                                               │
 │        └──► IReconNotificationHubService ──► SignalR Hub "/client" ────┼──► back to browser
 └──────────────────────────────────────────────────────────────────────┘
```

Every box above is real code in [CashTrax.Recon.Services/MQPubSub](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/)
and [Hubs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/). We'll walk them bottom-up: the durable
transport first, then the workers, then the in-proc pipeline, then the real-time push.

---

## 07.4 Azure Service Bus: queues vs topics

**Azure Service Bus** is a cloud message broker: a durable, ordered, transactional mailbox in the middle of
two pieces of code that never call each other directly. Two delivery shapes:

| | **Queue** | **Topic + Subscriptions** |
|---|---|---|
| Fan-out | One message → exactly **one** consumer (competing consumers) | One message → **every** subscription gets a copy |
| Use | Work distribution ("do this job once") | Publish/subscribe events ("tell everyone X happened") |
| In this repo | **This is what's used** — `ReconQueue`, `StartActionQueue`, `AIMatchActionDQ`, `RollbackQueue`, `JobStatusQueue`, … | not used |

This codebase is **queue-based** throughout: each step of a recon is a job dropped on a named queue, and one
worker per queue does it once. The queue names are not hard-coded — they're pulled from **Key Vault** via the
`SecretService` (Part 08), e.g. `_secretService.GetSecret("ReconQueue")` in
[ReconManagerService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/ReconManagerService.cs).

Three core guarantees a broker buys you, all of which this design leans on:

- **Durability** — the message is persisted; an API restart doesn't lose the job.
- **At-least-once delivery** — the broker re-delivers until a consumer *settles* the message (completes it).
  This is why **idempotency** matters (§07.6, §07.15).
- **Dead-lettering** — a message that fails too many times is moved to a dead-letter sub-queue instead of
  poisoning the queue forever.

---

## 07.5 The `ServiceBusClient` — one singleton, with retry

Talking to Service Bus goes through one SDK object, `ServiceBusClient`. It owns a TCP/AMQP connection and is
**expensive to create but cheap and thread-safe to share** — so it is registered exactly once, as a
**singleton**, in [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs):

```csharp
builder.Services.AddSingleton(sp =>
{
    var secret = sp.GetRequiredService<SecretService>();
    return new ServiceBusClient(
        secret.GetSecret("ServiceBusConnectionString"),
        new ServiceBusClientOptions
        {
            RetryOptions = new ServiceBusRetryOptions
            {
                Mode       = ServiceBusRetryMode.Exponential,
                MaxRetries = 3,
                Delay      = TimeSpan.FromSeconds(2),
                MaxDelay   = TimeSpan.FromSeconds(30)
            }
        });
});
```

Read the `RetryOptions` carefully — it's resilience built into the transport:

| Option | Value | Meaning |
|---|---|---|
| `Mode` | `Exponential` | back-off grows between attempts (2s, ~4s, ~8s…) instead of hammering at a fixed rate |
| `MaxRetries` | `3` | give up after 3 automatic retries of a *transient* failure |
| `Delay` | `2s` | base delay before the first retry |
| `MaxDelay` | `30s` | cap so exponential growth never waits longer than 30s |

This handles **transient** faults (a blip in the network, a throttle) automatically and invisibly. Only after
the retries are exhausted does the operation surface an exception. Picking **singleton** here is the textbook
correct lifetime (contrast Part 02/06: a singleton must not *capture* a scoped dependency — a connection
object holds none, so it's safe).

---

## 07.6 The producer: `IPublisher` / `Publisher`

The *send* side is a deliberately tiny, focused contract (Interface Segregation, Part 06 §06.5) in
[IPublisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Interface/IPublisher.cs):

```csharp
public interface IPublisher
{
    void Publish(string queueName, ParamsToPublish message);
    Task PublishAsync(string queueName, ParamsToPublish message, CancellationToken cancellationToken = default);
    void TurboMatchPublish(string queueName, turboMatchJob message);
    Task TurboMatchPublishAsync(string queueName, turboMatchJob message, CancellationToken cancellationToken = default);
}
```

The implementation [Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs) takes
the singleton client by constructor and funnels everything into one private generic `SendAsync<T>`:

```csharp
private async Task SendAsync<T>(string queueName, T message, CancellationToken cancellationToken)
{
    if (string.IsNullOrWhiteSpace(queueName))
        throw new ArgumentException("Queue name must be provided.", nameof(queueName));
    ArgumentNullException.ThrowIfNull(message);

    var messageString = JsonConvert.SerializeObject(message);          // 1. object → JSON
    var body          = Encoding.UTF8.GetBytes(messageString);         // 2. JSON → bytes
    var serviceBusMessage = new ServiceBusMessage(body)               // 3. wrap in envelope
    {
        ContentType = "application/json",
        MessageId   = Guid.NewGuid().ToString()                        // 4. idempotency key
    };

    await using var sender = _serviceBusClient.CreateSender(queueName); // 5. sender for this queue
    await sender.SendMessageAsync(serviceBusMessage, cancellationToken);// 6. send
}
```

Step by step:

1. **Serialize.** The payload becomes a JSON string (with **Newtonsoft.Json** — note the dual-serializer
   smell from Part 02/06: the framework uses System.Text.Json, this uses Newtonsoft).
2. **Encode.** Service Bus bodies are raw `byte[]`; JSON text is UTF-8 encoded.
3. **Wrap.** A `ServiceBusMessage` is the envelope; `ContentType` documents the body format for consumers.
4. **`MessageId = Guid.NewGuid()`** — a unique id per message. Service Bus can use this for **duplicate
   detection**, and consumers can use it to make processing **idempotent** (process-once even if the broker
   re-delivers; see at-least-once in §07.4). *Caveat:* a brand-new Guid per call only helps if the *same*
   logical job reuses the *same* id on a retry — a fresh Guid on every publish defeats dedup. Know what the
   field is *for*, and §07.15 revisits the gap.
5. **`CreateSender(queueName)`** — a lightweight per-queue sender, created with `await using` so it's disposed
   immediately after the send.
6. **`SendMessageAsync`** — the actual network call (covered by the retry policy from §07.5).

> **Pitfall already visible — sync-over-async.** The synchronous `Publish` is just:
> ```csharp
> public void Publish(string queueName, ParamsToPublish message)
>     => PublishAsync(queueName, message).GetAwaiter().GetResult();
> ```
> `.GetAwaiter().GetResult()` **blocks** the calling thread on an async operation. Part 03 flagged exactly
> this as a deadlock/thread-starvation hazard. It exists because some callers (e.g. inside the workflow
> manager's synchronous paths) aren't `async`. The right fix is to make those callers `async` and use
> `PublishAsync` everywhere. Several workers already do — `ReconManagerService` and `StartActionService` call
> `publisher.PublishAsync(...)` to report job status (see §07.7).

`Publisher` is registered **scoped** in `Program.cs`
(`AddScoped<IPublisher, …Publisher>()`), so each request — or each worker scope created via
`IServiceScopeFactory` (§07.7) — gets its own instance over the *shared singleton* client.

---

## 07.7 The consumer: `ServiceBusProcessor` inside a `BackgroundService`

Something has to *read* those queues. In this repo every consumer is a long-running worker built on
ASP.NET Core's **`BackgroundService`** (a base class implementing `IHostedService`, §07.8) that wraps a
Service Bus **`ServiceBusProcessor`**. The cleanest example is
[ReconManagerService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/ReconManagerService.cs):

```csharp
public class ReconManagerService : BackgroundService
{
    private readonly ServiceBusProcessor _processor;

    public ReconManagerService(/* …deps… */, ServiceBusClient serviceBusClient)
    {
        _processor = serviceBusClient.CreateProcessor(
            _secretService.GetSecret("ReconQueue"),
            new ServiceBusProcessorOptions
            {
                AutoCompleteMessages = false,   // we settle each message ourselves
                MaxConcurrentCalls   = 1        // process strictly one at a time
            });
    }

    protected override async Task ExecuteAsync(CancellationToken stoppingToken)
    {
        _processor.ProcessMessageAsync += ProcessMessageAsync;   // handler for each message
        _processor.ProcessErrorAsync   += ProcessErrorAsync;     // handler for transport errors
        await _processor.StartProcessingAsync(stoppingToken);    // begin the receive loop
    }
}
```

The two `ServiceBusProcessorOptions` matter:

- **`AutoCompleteMessages = false`** — *you* decide when a message is "done." On success you call
  `CompleteMessageAsync` (remove it from the queue); on failure `AbandonMessageAsync` (release it so it's
  re-delivered, and eventually dead-lettered). Auto-complete would mark a message done the instant the handler
  returns, even after a failure — usually not what you want for a multi-step job.
- **`MaxConcurrentCalls = 1`** — process one message at a time. Recon steps mutate shared state and must run
  in order, so concurrency is deliberately throttled to 1.

The handler shows the canonical *receive → deserialize → work → settle* loop:

```csharp
private async Task ProcessMessageAsync(ProcessMessageEventArgs args)
{
    try
    {
        var message    = args.Message.Body.ToString();
        var jobParams  = JsonConvert.DeserializeObject<ParamsToPublish>(message);    // unwrap envelope
        var techParams = JsonConvert.DeserializeObject<TechParamsToPublish>(jobParams.TechnicalParams);
        var reconParam = JsonConvert.DeserializeObject<ReconJob>(jobParams.JobParams);

        // …do the work: log to blob, report status to the JobStatusQueue, hand off to the channel…
        await _workflowChannel.Writer.WriteAsync(workflowModel, args.CancellationToken);

        await args.CompleteMessageAsync(args.Message, args.CancellationToken);        // settle: success
    }
    catch (Exception ex)
    {
        _logger.LogError(ex, "Error occurred while processing ReconManagerService …");
        await args.AbandonMessageAsync(args.Message, cancellationToken: args.CancellationToken); // re-deliver
        throw;
    }
}
```

Notice the **envelope-within-envelope** shape: the queue body is a [ParamsToPublish](../../CashTrax.Recon/CashTrax.Recon.Core/DTOs/ParamsToPublish.cs)
with two **stringified JSON** fields — `TechnicalParams` (a serialized
[TechParamsToPublish](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/TechParamsToPublish.cs): job id,
log folder, status) and `JobParams` (a serialized [ReconJob](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/ReconJob.cs):
recon id, as-of date, run-by). So each worker deserializes *twice*. It's verbose but lets the technical
plumbing and the business payload evolve independently.

`ReconManagerService` then does something important: it **bridges Service Bus to an in-process channel** —
`await _workflowChannel.Writer.WriteAsync(workflowModel)` hands the job from the durable transport into the
fast in-memory pipeline that the `ReconWorkflowManager` consumes (§07.10). That's the seam between the two
messaging worlds.

### Error handling: the `ProcessErrorAsync` deadlock trap

[StartActionService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/ActionServices/StartActionService.cs)
has the most instructive error handler — it documents a real SDK gotcha:

```csharp
private async Task ProcessErrorAsync(ProcessErrorEventArgs args)
{
    _logger.LogError(args.Exception, "Azure Service Bus processing error … {ErrorSource}", args.ErrorSource);

    bool isFatal = args.ErrorSource == ServiceBusErrorSource.Receive ||
                   args.Exception is ServiceBusException { IsTransient: false };
    if (isFatal)
    {
        // StopProcessingAsync must NOT be awaited directly inside ProcessErrorAsync —
        // doing so deadlocks because the SDK holds a lock that StopProcessingAsync waits on.
        // Fire-and-forget via Task.Run to break the deadlock.
        _ = Task.Run(() => _processor.StopProcessingAsync());
    }
}
```

The lesson: on a **non-transient** error (the retry policy can't help), stop the processor so it doesn't
"retry-flood," but **never `await StopProcessingAsync` from inside the error callback** — it deadlocks on a
lock the SDK already holds. The fire-and-forget `Task.Run` is the correct escape. This is the kind of
hard-won detail you only learn by hitting it.

### Lifecycle teardown

```csharp
public override async Task StopAsync(CancellationToken cancellationToken)
{
    await _processor.StopProcessingAsync(cancellationToken);
    await _processor.DisposeAsync();
}
```

When the host shuts down, the worker stops the receive loop and disposes the processor — a clean drain
(in-flight messages finish or are abandoned for re-delivery).

---

## 07.8 Hosted services & `BackgroundService` — and the pipeline that's switched off

### What a hosted service is

An **`IHostedService`** is any object whose lifetime the ASP.NET Core host manages: it's `StartAsync`-ed when
the app starts and `StopAsync`-ed when the app shuts down. **`BackgroundService`** is the convenient base
class that turns that into a single method you override:

| Member | When it runs | What this repo does in it |
|---|---|---|
| `StartAsync` | host startup (provided by `BackgroundService`) | calls your `ExecuteAsync` |
| `ExecuteAsync(CancellationToken)` | the long-running body | hook processor events + `StartProcessingAsync`, or loop a channel reader |
| `StopAsync` | graceful shutdown | stop & dispose the Service Bus processor |

The `CancellationToken` (`stoppingToken`) is *the* shutdown signal — when the host stops, it's cancelled, and
every `await … (stoppingToken)` unwinds cleanly. Honoring it is what makes shutdown graceful instead of a hard
kill mid-job.

> **Why workers can't just inject scoped services.** A `BackgroundService` is effectively a **singleton** —
> it lives for the whole app. So it **cannot** hold a scoped dependency like a repository or `DbContext`
> directly (that's the *captive dependency* bug from Part 02/06). Instead every worker injects
> `IServiceScopeFactory` and opens a fresh scope **per message**:
> ```csharp
> using var scope = _scopeFactory.CreateScope();
> var publisher = scope.ServiceProvider.GetRequiredService<IPublisher>();
> ```
> You'll see this `CreateScope()` pattern in *every* worker — it's the correct bridge from a singleton worker
> to per-unit-of-work scoped services.

### The big switch: most workers are commented out

Here is the most important architectural fact in this part. Open
[ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs) and look
at the registration block:

```csharp
// services.AddHostedService<AINotesActionService>();
// services.AddHostedService<AIMatchActionService>();
//// services.AddHostedService<BreaksActionServcie>();
// services.AddHostedService<StartActionService>();
// services.AddHostedService<ReconManagerService>();
// services.AddHostedService<RollbackService>();
// services.AddHostedService<FInalService>();
// services.AddHostedService<ReconStatusUpdateService>();
// services.AddHostedService<AIMatchAPIService>();
// services.AddHostedService<AIMatchResultService>();
// services.AddHostedService<CallbackService>();
//services.AddHostedService<ReportActionService>();
//services.AddHostedService<ManualMatchSaveService>();
//services.AddHostedService<WebSocketRequestTaskService>();
//services.AddHostedService<AIMatchWorkflowManager>();
//services.AddHostedService<FileExportService>();
//services.AddHostedService<ReconWorkflowManager>();
//services.AddHostedService<CustomFileImportService>();
```

**Every** background worker is commented out. The classes exist and compile, but none are registered, so the
host starts **none** of them. The architectural intent — a full **queue-driven worker pipeline** — is laid
out but currently dormant. Each disabled worker maps to one stage:

| Worker | Reads queue / channel | Stage it would run |
|---|---|---|
| `ReconManagerService` | `ReconQueue` → `ReconWorkflowModel` channel | entry point: accept a recon job, kick off the workflow |
| `StartActionService` | `StartActionQueue` | build the recon task + snapshot, then queue the AI-match step |
| `AIMatchActionService` | `AIMatchActionDQ` → `AIMatchWorkflowModel` channel | assemble the AI-match request, hand to the AI workflow |
| `AIMatchAPIService` / `AIMatchResultService` | AI queues | call the external AI-match API / handle its result |
| `ReconWorkflowManager` | `ReconWorkflowModel` + `…Response` channels | orchestrate Start → AIMatch → Finalize (state machine, §07.10) |
| `FInalService` | finalize queue | finalize the recon and build the snapshot |
| `RollbackService` | `RollbackQueue` | undo a recon run |
| `ReconStatusUpdateService` | status queue | propagate job status |
| `WebSocketRequestTaskService` | `WebSocketRequestType` channel | turn an inbound socket request into an "AI Notes" job |

> **Why does this matter so much?** Because the *producers* are still live. A controller or service can call
> `publisher.Publish("ReconQueue", …)` and the message will sit in the queue **forever** with no consumer to
> drain it (§07.15). When you read this code, "is the matching `AddHostedService<…>` line commented out?" is
> the first question to ask about any job that "isn't running." Turning the pipeline on is a *wiring* change in
> this one file — not a redesign — exactly because everything goes through DI (Part 06 §06.6).

---

## 07.9 `System.Threading.Channels` — the in-process pipeline

Between workers, this repo doesn't go back through Service Bus for every hop — it uses
**`System.Threading.Channels`**, an in-memory, thread-safe **producer/consumer queue**. Think of a `Channel<T>`
as a typed pipe: producers `Write` items at one end, consumers `Read` them at the other, and the channel
handles all the locking and async signalling.

They're registered as **singletons** in `ServiceCollectionExtension.cs` so producer and consumer share the
same instance:

```csharp
services.AddSingleton(Channel.CreateUnbounded<WebSocketRequestType>());
services.AddSingleton(Channel.CreateUnbounded<AIMatchWorkflowModelResponse>());
services.AddSingleton(Channel.CreateUnbounded<ReconWorkflowModelResponse>());
services.AddSingleton(Channel.CreateUnbounded<ReconWorkflowModel>());
```

### Bounded vs unbounded (and backpressure)

| | `CreateUnbounded<T>()` (what this repo uses) | `CreateBounded<T>(capacity)` |
|---|---|---|
| Capacity | unlimited | fixed |
| If producer outruns consumer | queue grows without limit → **memory risk** | producer **waits** (backpressure) once full |
| Use | bursts are small/known | you must protect memory under sustained overload |

**Backpressure** is the property a *bounded* channel gives you: when the buffer is full, `WriteAsync` blocks
the producer until the consumer catches up — a natural throttle. The unbounded channels here trade that safety
for simplicity; under a flood, an unbounded channel can grow until the process runs out of memory (§07.15).

### Writing and reading

The producer side (here, `ReconManagerService` bridging from Service Bus):

```csharp
await _workflowChannel.Writer.WriteAsync(workflowModel, args.CancellationToken);
```

The consumer side uses an **async stream** (`IAsyncEnumerable<T>` + `await foreach`, Part 03) that yields each
item as it arrives and suspends — without blocking a thread — when the channel is empty:

```csharp
await foreach (var requestModel in _requestChannel.Reader.ReadAllAsync(ct))
{
    // process one item…
}
```

[WebSocketRequestTaskService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/WebSocketRequestTaskService.cs)
is the simplest end-to-end channel consumer: a `BackgroundService` that `await foreach`-es a
`Channel<WebSocketRequestType>`, and for each request opens a scope and creates an "AI Notes" job. Its
producer is the `WebSocketManager` (§07.13), which writes to the *same* singleton channel when a socket
message of type `AITransactionNotes` arrives.

### Channels vs Service Bus — pick the right pipe

| | `Channel<T>` (in-proc) | Azure Service Bus (cross-proc) |
|---|---|---|
| Scope | one process only | across processes / machines |
| Durability | **lost on restart** (in memory) | durable, survives restarts |
| Latency | nanoseconds | network round-trip |
| Delivery guarantee | none beyond the process | at-least-once, retries, dead-letter |
| Use here | fast hops *within* one worker host | the durable entry/exit points of the pipeline |

The design uses each for what it's good at: Service Bus to *accept* a job durably, then a `Channel<T>` to move
it between the in-process stages cheaply.

---

## 07.10 The in-process orchestrator: `ReconWorkflowManager`

[ReconWorkflowManager.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/ReconWorkflowManager.cs) is the
brain that ties the channels together — a `BackgroundService` running **two** consumer loops concurrently:

```csharp
protected override async Task ExecuteAsync(CancellationToken stoppingToken)
{
    await Task.WhenAll(
        ProcessRequestItem(stoppingToken),   // reads Channel<ReconWorkflowModel>  (new jobs)
        ProcessResponse(stoppingToken)       // reads Channel<ReconWorkflowModelResponse> (step results)
    );
}
```

(`Task.WhenAll` runs both loops at once and only completes when both do — Part 03.)

It keeps in-flight workflows in a thread-safe **`ConcurrentDictionary<long, ReconWorkflowModel>`** cache keyed
by job id, and drives a **state machine** over the `ReconWorkflowActionItem` enum. When a step reports
success, it builds the *next* step's job:

```csharp
switch (response.ActionId)
{
    case ReconWorkflowActionItem.Start:     // Start done → queue AI Match
        var jobId = await BuildReconActionJob(reconJobParams, logger, ReconWorkflowActionItem.AIMatch);
        break;
    case ReconWorkflowActionItem.AIMatch:   // AI Match done → queue Finalize
        jobId = await BuildReconActionJob(reconJobParams, logger, ReconWorkflowActionItem.Finalize);
        break;
    case ReconWorkflowActionItem.Finalize:  // all done
        await UpdateJobStatus(6, workflow);
        RemoveCacheItem(response.ReconJobId, logger);
        break;
}
```

On any failure it marks the master job failed, unlocks the recon task, and evicts it from the cache. This is a
hand-rolled **orchestration** (one coordinator drives the steps) as opposed to **choreography** (each worker
independently reacts to the next event) — a system-design distinction Part 09 develops. The pattern is sound;
remember it is part of the **currently-disabled** pipeline (§07.8).

> **`ConcurrentDictionary` is the right call here.** Two loops (`ProcessRequestItem` adds, `ProcessResponse`
> reads/removes) touch the cache from different async flows. A plain `Dictionary<,>` would corrupt under
> concurrent access; `ConcurrentDictionary` makes `TryAdd`/`TryGetValue`/`TryRemove` atomic. This is the
> in-memory counterpart to "the broker is durable" — fast, but **lost on restart**, so a crash mid-workflow
> loses the cached state (the durable record lives in the DB job status, not here).

---

## 07.11 SignalR — pushing results back to the browser

Service Bus and channels move work *forward*; the user still needs to **see** progress. HTTP is request/reply
— the server can't speak unless asked. **SignalR** solves that: it's an abstraction over a persistent
connection (WebSockets when available) that lets the **server call methods on the client**.

> **Self-hosted, not Azure SignalR.** Despite the package name, `Program.cs` calls `AddSignalR(...)`, **not**
> `AddAzureSignalR(...)`. The hub runs *inside this API process* and keeps connection/group state **in
> memory**. That's simple, and it's also the root of the scale-out problem in §07.15.

### Registration and the hub endpoint

```csharp
builder.Services.AddSignalR(options =>
{
    options.EnableDetailedErrors    = builder.Environment.IsDevelopment();
    options.KeepAliveInterval       = TimeSpan.FromSeconds(30);   // server ping cadence
    options.ClientTimeoutInterval   = TimeSpan.FromSeconds(60);   // drop a client silent this long
});
// …later, in the pipeline:
app.UseWebSockets();
app.MapHub<NotificationHub>("/client");   // the hub lives at /client
```

The frontend connects to `https://<host>/client`; SignalR first does a `POST /client/negotiate` handshake,
then upgrades to a WebSocket.

### The hub

[NotificationHub.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/NotificationHub.cs) is a `Hub` subclass,
marked `[Authorize]` so only authenticated connections succeed (Part 08):

```csharp
[Authorize]
public class NotificationHub : Hub
{
    public override async Task OnConnectedAsync()
    {
        var userId      = Context.UserIdentifier;                             // from JWT "sub" claim
        var queryUserId = Context.GetHttpContext()?.Request.Query["userId"].ToString();

        if (!string.IsNullOrEmpty(queryUserId))
            await Groups.AddToGroupAsync(Context.ConnectionId, queryUserId);  // join a per-user group

        await base.OnConnectedAsync();
    }

    public override async Task OnDisconnectedAsync(Exception? exception) { /* log + base */ }

    public async Task SendMessage(SocketMessage message)   // client → server invocation
    {
        if (message.SendToAdmin && message.AdminId != null)
            await Clients.User(message.AdminId.ToString()).SendAsync("ReceiveMessage", message);
        else if (!string.IsNullOrEmpty(message.ReceiverId))
            await Clients.User(message.ReceiverId).SendAsync("ReceiveMessage", message);
    }
}
```

Four SignalR concepts, all visible here:

- **`OnConnectedAsync` / `OnDisconnectedAsync`** — lifecycle hooks per connection. On connect, the hub reads a
  `userId` and joins a **group** (a named set of connections you can address together).
- **`Context.UserIdentifier`** — the authenticated user id. `Program.cs` sets `NameClaimType = "sub"`, so this
  comes from the B2C JWT's `sub` claim. That's what makes `Clients.User(id)` work without manual bookkeeping.
- **`Clients.User(id).SendAsync("ReceiveMessage", payload)`** — server → client: invoke the client's
  `ReceiveMessage` handler. `"ReceiveMessage"` is the agreed contract; the Vue client subscribes to that name.
- **`Clients.Group(name).SendAsync(...)`** — send to everyone in a group (e.g. every tab a user has open, or a
  screen-specific group).

### The app-facing wrapper: `IReconNotificationHubService`

Business code shouldn't manipulate `IHubContext` directly. The wrapper
[ReconNotificationHubService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/ReconNotificationHubService.cs)
(contract [IReconNotificationHubService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/IReconNotificationHubService.cs))
exposes intent-named methods and hides the SignalR plumbing:

```csharp
public class ReconNotificationHubService : IReconNotificationHubService
{
    private readonly IHubContext<NotificationHub> _hubContext;   // send without being "in" a connection

    public async Task SendToUser(string userId, SocketMessage message)
        => await _hubContext.Clients.User(userId).SendAsync("ReceiveMessage", message);

    public async Task SendToScreenAsync(string userId, string screenName, object payload)
    {
        string groupName = $"{userId}-{screenName.ToLower()}";      // e.g. "user123-reconciliation"
        await _hubContext.Clients.Group(groupName).SendAsync("ReceiveMessage", payload);
    }
    // …SendToGroupAsync, SendToAllAsync…
}
```

`IHubContext<THub>` is the key: it lets code **outside** a hub method (a worker, a controller, a service) push
to clients. A worker calls it like this (from `StartActionService`):

```csharp
using var scope = _scopeFactory.CreateScope();
var hub = scope.ServiceProvider.GetRequiredService<IReconNotificationHubService>();
await hub.SendToUser(receiverId, socketMessage);   // "Start Action is in progress / Completed / Failed"
```

A controller can do the same — [ReconSignalRController](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/ReconSignalRController.cs)
exposes `POST /api/ReconSignalR/send` that calls `SendToUser`, handy for testing the push path.

---

## 07.12 The WebSocket auth handshake (`access_token` query string)

There's a real-world quirk hiding in `Program.cs`. JWT auth normally reads the token from the
`Authorization: Bearer …` HTTP **header** — but **a browser WebSocket cannot set custom headers**. SignalR's
workaround is to pass the token as a **query-string** parameter, and the server must be told to look there:

```csharp
options.Events = new JwtBearerEvents
{
    OnMessageReceived = context =>
    {
        var accessToken = context.Request.Query["access_token"];
        var path        = context.HttpContext.Request.Path;

        // For the SignalR hub path, lift the token out of the query string.
        if (!string.IsNullOrEmpty(accessToken) && path.StartsWithSegments("/client"))
            context.Token = accessToken;

        return Task.CompletedTask;
    },
    // OnTokenValidated also enforces the B2C scope + policy — see Part 08.
};
```

So the client connects to `wss://<host>/client?access_token=<jwt>&userId=<id>`, and `OnMessageReceived` copies
that token into the normal validation path. The `path.StartsWithSegments("/client")` guard is important — you
only want to honor query-string tokens for the hub endpoint, not for ordinary REST calls. The full B2C/JWT
story (issuer, audience, the `scp`/`tfp` checks, the dev auth handler) is Part 08; this section is just the
**WebSocket-specific** piece.

---

## 07.13 Two real-time stacks (a migration in progress)

Confusingly, this repo has **two** server→client mechanisms living side by side:

| | Raw WebSockets | SignalR |
|---|---|---|
| Server object | [WebSocketManager](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/WebSocketManager.cs) (custom) | [NotificationHub](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/NotificationHub.cs) + `IReconNotificationHubService` |
| Endpoint | `GET /api/WebSocket/GetWebSocket?userId=…` | `/client` (`MapHub`) |
| Connection store | `ConcurrentDictionary<string, WebSocket>` in a **singleton** | SignalR's own in-memory groups |
| Framing/reconnect/groups | hand-rolled | built in |

`WebSocketManager` is registered as a **singleton** and accepts connections via
[WebSocketController](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/WebSocketController.cs):

```csharp
var webSocket = await HttpContext.WebSockets.AcceptWebSocketAsync();
await _webSocketManager.HandleConnection(userId, webSocket);   // stores socket, loops ReceiveAsync
```

You can see the **transition** in `StartActionService`: it has *both* a `SendSocketMessage` (raw, via
`WebSocketManager`) and a `SendSignalRMessage` (via `IReconNotificationHubService`), and at every call site the
raw one is **commented out** in favor of the SignalR one:

```csharp
//await SendSocketMessage(reconParam.RunBy.ToString(), socketMessage);
await SendSignalRMessage(reconParam.RunBy.ToString(), socketMessage);
```

So the direction of travel is **raw WebSockets → SignalR**. SignalR is the better default (it handles
negotiation, transport fallback, reconnection, groups, and scale-out backplanes for you — Part 09). When you
touch real-time code, prefer the SignalR path; the raw `WebSocketManager` is legacy still kept alive mainly for
the AI-Notes channel hop (§07.9).

> **A correct DI detail worth copying.** `WebSocketManager` is a singleton but needs scoped services
> (`IReconTaskService`) to handle messages. It injects `IServiceProvider` and opens a scope on demand
> (`using var scope = _serviceProvider.CreateScope();`) — the same captive-dependency fix as the workers
> (§07.8). One blemish: `this.UserDetails = reconTaskService.GetUserDetails().Result;` blocks on an async call
> (`.Result`) — the §07.6 sync-over-async smell again.

---

## 07.14 The end-to-end async workflow (intended)

Putting every piece together, here is the *intended* life of one automated ("touchless") reconciliation — the
shape the disabled pipeline (§07.8) would run:

```
1. Browser → POST (run recon)          [synchronous, returns in ms]
2. API: create job record, then
   IPublisher.Publish("ReconQueue", ParamsToPublish)     ──► [ Service Bus: ReconQueue ]   (durable)
                                                                       │
3. ReconManagerService (BackgroundService) consumes ReconQueue
   • report status to JobStatusQueue (Publish)
   • Writer.WriteAsync(ReconWorkflowModel)               ──► [ Channel<ReconWorkflowModel> ] (in-proc)
                                                                       │
4. ReconWorkflowManager.ProcessRequestItem reads the channel
   • BuildReconActionJob(Start) → creates a "Start" job  ──► [ Service Bus: StartActionQueue ]
                                                                       │
5. StartActionService consumes StartActionQueue
   • build recon task + snapshot
   • SendSignalRMessage("Start Action in progress / Completed")  ─────────────► Browser (SignalR /client)
   • Writer.WriteAsync(ReconWorkflowModelResponse{Start, Success}) ──► [ Channel<…Response> ]
                                                                       │
6. ReconWorkflowManager.ProcessResponse reads the response
   • Start succeeded → BuildReconActionJob(AIMatch)       ──► [ Service Bus: AIMatchActionDQ ]
                                                                       │
7. AIMatchActionService → AIMatchWorkflowManager → external AI API → result
   • on each step: SendSocketMessage / SignalR push       ─────────────────────► Browser
   • response{AIMatch, Success} back on the channel
                                                                       │
8. ReconWorkflowManager: AIMatch done → Finalize job; Finalize done → mark master job complete (status 6)
   • final SignalR push                                   ─────────────────────► Browser "Completed"
```

The user's request returned at step 2 in milliseconds; steps 3–8 happen on workers over the following minutes,
and the browser learns about each transition through SignalR. That separation — **tiny synchronous accept, big
asynchronous fulfilment, real-time notification** — is the whole point of this part, and the pattern Part 09
generalizes into "queue-based load leveling + stateless workers."

---

## 07.15 Common pitfalls

- **Sync-over-async (`.GetAwaiter().GetResult()` / `.Result`).** `Publisher.Publish`, the workflow manager's
  synchronous `publisher.Publish(...)` calls, and `WebSocketManager`'s `GetUserDetails().Result` all block a
  thread on async work — a deadlock and thread-starvation risk (Part 03). Make the call chain `async` and use
  `PublishAsync` / `await` throughout.
- **Producers live, consumers commented out.** Because every `AddHostedService<…>` is disabled (§07.8), a
  `Publish("ReconQueue", …)` succeeds but **nothing ever consumes the message** — it accumulates in the queue
  (and silently expires / dead-letters). Before debugging "my job didn't run," check whether the worker is
  even registered.
- **`MessageId = Guid.NewGuid()` per send doesn't dedup retries.** A fresh Guid on every publish means a
  re-published *logical* job looks like a new message. For real idempotency, derive the id from the job
  (e.g. the recon job id) so the broker's duplicate-detection and consumer-side checks actually fire.
- **Double-settling a Service Bus message.** [AIMatchActionService](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/ActionServices/AIMatchActionService.cs)
  sets `AutoCompleteMessages = true` **and** calls `await args.CompleteMessageAsync(...)` manually. With
  auto-complete on, the processor settles the message after the handler returns — completing it yourself first
  makes the auto-complete throw on an already-settled message. Pick one: either `AutoComplete = false` + manual
  settle (as `ReconManagerService` does), or `AutoComplete = true` and **no** manual call.
- **`Abandon` then `throw`.** Several handlers `AbandonMessageAsync(...)` and then `throw;`. Abandon already
  re-queues the message for redelivery; the extra `throw` just bubbles into `ProcessErrorAsync` redundantly.
  Decide whether you want redelivery (abandon, don't rethrow) or dead-lettering on a poison message
  (`DeadLetterMessageAsync`), and do exactly one.
- **Unbounded channels = unbounded memory.** `Channel.CreateUnbounded<T>()` has no backpressure (§07.9). If a
  producer outruns its consumer (or the consumer worker is disabled), the channel grows until the process OOMs.
  Use `CreateBounded<T>(capacity)` with a `FullMode` when sustained overload is possible.
- **Self-hosted SignalR doesn't scale out.** Connections and groups live **in this process's memory**
  (§07.11). With more than one API instance behind a load balancer, a message sent from instance A won't reach
  a user connected to instance B. Production needs a **backplane** (the Azure SignalR Service, or a Redis
  backplane). Same problem afflicts the raw `WebSocketManager`'s in-memory `ConcurrentDictionary`. (Part 09
  develops stateless scale-out.)
- **WebSocket auth needs the query-string token.** A WebSocket can't send the `Authorization` header, so the
  `OnMessageReceived` event must lift `access_token` from the query string for the `/client` path (§07.12).
  Forget that and the hub returns 401 on connect even with a valid token.
- **Captive dependencies in singleton workers/managers.** A `BackgroundService` and the singleton
  `WebSocketManager` must **not** inject scoped services directly — open a scope per unit of work via
  `IServiceScopeFactory` / `IServiceProvider.CreateScope()`. The repo does this correctly; copy the pattern,
  don't shortcut it.
- **Dual JSON libraries on the wire.** Publishers/consumers serialize with **Newtonsoft.Json** while the API
  layer uses **System.Text.Json** (Part 02/06). They have different defaults; keep one serializer per boundary
  and be deliberate about which is in play for message bodies.

---

## 07.16 Check yourself

1. Why can't a 6-minute reconciliation run be done synchronously inside the HTTP request? Name two distinct
   failure modes.
2. What is the difference between "async" as in `async`/`await` (Part 03) and "asynchronous" as in messaging?
3. Why is `ServiceBusClient` registered as a **singleton**, and what would break if it were scoped?
4. Walk through the six steps of `Publisher.SendAsync<T>`. What is the `MessageId` for, and why does a fresh
   `Guid` per call not actually give you idempotency?
5. In a Service Bus worker, what do `AutoCompleteMessages = false` and `MaxConcurrentCalls = 1` each do, and
   when must you call `CompleteMessageAsync` vs `AbandonMessageAsync`?
6. Why must a `BackgroundService` use `IServiceScopeFactory.CreateScope()` instead of injecting a repository
   directly? What's the name of the bug it avoids?
7. Contrast a `Channel<T>` with an Azure Service Bus queue. When does this repo use each, and what does
   "unbounded" give up?
8. The whole worker pipeline is registered but commented out. What's the observable consequence for a message
   published to `ReconQueue`, and where would you turn the pipeline on?
9. Why does SignalR need `access_token` in the query string, and why does self-hosted SignalR fail across
   multiple API instances?

<details><summary>Answers</summary>

1. Any two of: it **blocks a thread** for minutes (thread-pool starvation under load); it **exceeds HTTP
   timeouts** (browser/load balancer/APIM kill it); a **process restart loses** the in-memory job with no
   retry; it **couples** the caller to the worker's availability.
2. `async`/`await` is about **not blocking a thread while waiting** within a *single* logical call that still
   returns its result to the caller. Messaging is about **handing work to a different process** and **not
   waiting** for a result at all — a different (architectural) kind of decoupling.
3. `ServiceBusClient` owns an expensive, thread-safe AMQP connection meant to be shared app-wide; creating one
   per scope/request would churn connections and waste resources. It holds no scoped state, so singleton is
   safe (no captive-dependency risk).
4. Serialize (Newtonsoft) → UTF-8 encode to `byte[]` → wrap in `ServiceBusMessage` with `ContentType` and
   `MessageId` → `CreateSender(queue)` (with `await using`) → `SendMessageAsync` (covered by retry policy).
   `MessageId` enables broker duplicate-detection / consumer idempotency, but a **new Guid every send** makes a
   re-published job look brand-new, so dedup never triggers — you'd derive the id from the job instead.
5. `AutoCompleteMessages = false` means *you* settle each message explicitly; `MaxConcurrentCalls = 1`
   processes one message at a time (serial). Call `CompleteMessageAsync` on success (remove from queue),
   `AbandonMessageAsync` on failure (release for redelivery, eventually dead-lettered).
6. A `BackgroundService` is effectively a singleton; injecting a scoped service (repository/`DbContext`) would
   **capture** it for the app's lifetime — the **captive dependency** bug. Opening a scope per message gives a
   correctly-lived scoped instance each time.
7. `Channel<T>` is in-process, in-memory, nanosecond-latency, **lost on restart**, no delivery guarantees;
   Service Bus is cross-process, durable, network-latency, at-least-once with retries/dead-letter. The repo
   uses Service Bus for the durable entry/exit hops and `Channel<T>` for fast in-process stage-to-stage hops.
   "Unbounded" gives up **backpressure** — under overload it can grow until the process runs out of memory.
8. The message is published successfully but **never consumed** — it sits in the queue and silently
   expires/dead-letters. Turn it on by uncommenting the relevant `services.AddHostedService<…>()` lines in
   [ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs).
9. Browser WebSockets can't set custom headers, so the JWT is passed as `?access_token=…` and the
   `OnMessageReceived` event lifts it for the `/client` path. Self-hosted SignalR keeps connections/groups in
   **process memory**, so with multiple instances a push from one instance can't reach a client connected to
   another — it needs a backplane (Azure SignalR Service or Redis).
</details>

---

Next: **[Part 08 — Security, Config & Cross-cutting Concerns](08-security-config-crosscutting.md)** — the JWT/
Azure AD B2C validation (`scp`/`tfp` checks, the dev auth handler), Key Vault secret loading, CORS for the SPA
and WebSockets, Serilog → Blob logging, and the commented-out exception-handling middleware this part kept
referencing.
