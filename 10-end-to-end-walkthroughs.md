# Part 10 — Putting It All Together: End-to-End Walkthroughs & Glossary

> Goal: stop learning concepts in isolation and **trace real requests through the whole system**, file by
> file. We follow two flows end to end — a **synchronous read** (`GET /api/Breaks/GetCashBreaks`) and the
> **asynchronous reconciliation workflow** (HTTP → Service Bus → worker → SignalR) — then give you a
> "**if you change X, what files do you touch**" map, a consolidated **glossary**, a one-page **concept→file
> cheat sheet**, and a **where to go next** reading list. This is the capstone: after it you should be able to
> navigate and extend `CashTrax.Recon` confidently.

← Back: [Part 09 — System Design Concepts](09-system-design.md) · (end of the core curriculum)

---

## 10.1 How to read a flow

Every request in this app crosses the **same four layers** in the same direction (Part 06):

```
   Api (controller)  ──►  Services (business logic)  ──►  Infrastructure (EF/repo)  ──►  Core (entities/DTOs)
        thin                  orchestration                   data access                  shapes & contracts
```

The trick to reading any feature is to find its **four files** — controller, service interface+impl,
repository, and the DTO it returns — and read them in that order. Flow A makes the pattern concrete.

---

## 10.2 Flow A — synchronous read: `GET /api/Breaks/GetCashBreaks`

A user opens the Cash Breaks grid. The SPA calls
`GET /api/Breaks/GetCashBreaks?model=<url-encoded-json>`. Here is the complete journey.

### Step 0 — the wire and the middleware pipeline

Kestrel receives the HTTP request and runs it through the pipeline configured in
[Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) (Part 04, Part 08 §08.9), **in this order**:

```
HTTPS redirect → Routing → CORS → Authentication → Authorization → (WebSockets) → MapControllers
```

- **Routing** matches the URL to `BreaksController.GetCashBreaks`.
- **CORS** confirms the SPA's origin is on the `cashtraxuiOrigins` allow-list (Part 08 §08.8).
- **Authentication** validates the JWT (prod) or fabricates a dev identity (Part 08 §08.4–08.6), producing a
  `ClaimsPrincipal`.
- **Authorization** sees `[Authorize]` on the controller and lets the authenticated user through (Part 08
  §08.10). An anonymous request would be rejected with **401 here**, before any of our code runs.

### Step 1 — the controller (Api layer)

[BreaksController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/BreaksController.cs):

```csharp
[Authorize]
[Route("api/[controller]")]      // → /api/Breaks
[ApiController]
public class BreaksController : ControllerBase
{
    private readonly IBreaksService _breaksService;   // injected (Part 04 DI)

    [HttpGet("GetCashBreaks")]    // → GET /api/Breaks/GetCashBreaks
    public async Task<ActionResult<ResponseModel<BreakTransactionDTO>>> GetCashBreaks([FromQuery] string model)
    {
        var models = JsonConvert.DeserializeObject<ServerModels>(model);   // (1) parse the JSON blob
        var type   = LedgerTypesEnum.Cash.ToString();                      // (2) "Cash"
        var result = await _breaksService.GetBreaksList(models, type);     // (3) delegate to the service
        return result;                                                     // (4) serialized to JSON
    }
}
```

Four things to notice:

1. **The query-string-JSON binding quirk (Part 04 §model-binding).** Instead of typed model binding, the grid
   state (filters, sorting, paging) arrives as **one URL-encoded JSON string** in `?model=…` and is parsed by
   hand with **Newtonsoft** `JsonConvert.DeserializeObject<ServerModels>`. This is flexible but **bypasses
   `[ApiController]` model validation** and parses untrusted JSON manually (Part 08 §08.13). The idiomatic
   alternative is `[FromBody]` with a typed model.
2. **Thin controller (Part 06 SOLID-S).** The controller does *no* business logic — it parses input, picks the
   ledger type, and delegates. All real work is in the service.
3. **`ActionResult<ResponseModel<BreakTransactionDTO>>`** — the action returns the **`ResponseModel<T>`
   envelope** convention (paging metadata + data) the whole API uses (§10.4).
4. **It depends on `IBreaksService`, an interface** (Part 06 Dependency Inversion), resolved by DI to
   `BreaksService` per the registration in
   [ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs)
   (`services.AddTransient<IBreaksService, BreaksService>()`).

### Step 2 — the service (Services layer)

[BreaksService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/BreaksService.cs):

```csharp
public class BreaksService : IBreaksService
{
    private readonly IBreaksRepository _breaksRepository;   // depends on a Core interface (DIP)

    public async Task<ResponseModel<BreakTransactionDTO>> GetBreaksList(ServerModels model, string type)
    {
        try
        {
            var data = await _breaksRepository.GetBreaksList(model, type);   // (1) ask the repo for data
            return new ResponseModel<BreakTransactionDTO>                    // (2) wrap in the envelope
            {
                Page       = data.Page,
                PageCount  = data.PageCount,
                PageSize   = data.PageSize,
                TotalCount = data.TotalCount,
                returnData = data
            };
        }
        catch (Exception ex) { throw; }   // ✅ bare throw preserves the stack (contrast AzureHelper's `throw ex;`)
    }
}
```

The service is the **orchestration seam**: here it's a thin pass-through that copies paging metadata into the
envelope, but this is where business rules, multi-repository coordination, and mapping would live for richer
features. Note it depends on **`IBreaksRepository`** (Core), not on EF directly — so the business logic is
testable with a mock repository (Part 06).

### Step 3 — the repository & EF Core (Infrastructure layer)

`BreaksRepository.GetBreaksList(model, type)` turns the `ServerModels` grid state (filters/sort/page) into a
LINQ query over the `CashTraxContext` `DbContext` (Part 05). Read-only queries use **`AsNoTracking()`** for
speed; paging produces the `Page/PageCount/PageSize/TotalCount` numbers; and EF Core translates the LINQ into
a parameterized **SQL `SELECT … WHERE … ORDER BY … OFFSET/FETCH`** against Azure SQL. The rows come back as
**entities**, are mapped to **`BreakTransactionDTO`** (AutoMapper or manual projection, Part 06), and returned
up to the service.

> **Where the Part 05/09 performance pitfall bites:** if the filtering path goes through the base
> `Repository.GetQueryableList(Func<T,bool> …)`, the `Func` predicate forces **client-side evaluation** — rows
> load into memory and filter in C#. On a large breaks table that's the scaling bug from Part 09 §09.7; the
> fix is `Expression<Func<T,bool>>` so the filter becomes SQL.

### Step 4 — the response comes back out

```
BreaksRepository ─(entities→DTO)→ BreaksService ─(wrap)→ ResponseModel<BreakTransactionDTO>
        ↑                                                          │
     SQL/EF                                                        ▼
   Azure SQL                                   BreaksController returns it → ASP.NET Core serializes to JSON
```

On the way out, ASP.NET Core serializes the `ResponseModel<BreakTransactionDTO>` with **System.Text.Json**,
and the `UtcDateTimeConverter` registered in `Program.cs` (`AddJsonOptions`) ensures every `DateTime` is
emitted as **UTC** so the browser doesn't misinterpret timezones. The 200 OK with the JSON body reaches the
SPA, which binds it to the grid.

> **Dual-serializer footnote (Part 02/06/07):** the request was parsed with **Newtonsoft** (in the controller)
> but the response is written with **System.Text.Json** (the framework). Two serializers with different
> defaults on the two halves of one request — keep that in mind when a date or null behaves unexpectedly.

### Flow A, condensed

```
Browser GET /api/Breaks/GetCashBreaks?model=…
  → Kestrel → [Routing→CORS→AuthN→AuthZ]                         Program.cs           (Part 04/08)
  → BreaksController.GetCashBreaks                               BreaksController.cs   (Api)
       JsonConvert.DeserializeObject<ServerModels>(model)        (Newtonsoft)
  → IBreaksService.GetBreaksList(models, "Cash")                 BreaksService.cs      (Services)
  → IBreaksRepository.GetBreaksList(model, "Cash")               BreaksRepository.cs   (Infrastructure)
  → CashTraxContext / EF Core → SQL → entities                  CashTraxContext.cs    (Part 05)
  → map entities → BreakTransactionDTO                           (AutoMapper, Part 06)
  → wrap in ResponseModel<BreakTransactionDTO>                   BreaksService.cs
  → System.Text.Json (+ UtcDateTimeConverter) → 200 OK          Program.cs
```

Total time: milliseconds. This is the **synchronous request/response** shape — most of the API works exactly
this way.

---

## 10.3 Flow B — asynchronous workflow: run a reconciliation

Some work can't fit in a request (Part 07 §07.1): a recon reads ledgers, builds a snapshot, calls an external
AI-match API, and finalizes — minutes of work. So the request only *starts* it, and the result is pushed back
over SignalR later. This is the **intended** path; remember from Part 07 §07.8 that the worker registrations
are currently **commented out**, so today the producers run but nothing consumes — we describe the full design.

```
 1. Browser ─POST "run recon"────────────────────────────────────────────────►  [returns in ms]
        │  Controller validates, creates a job record
        ▼
 2. IPublisher.Publish("ReconQueue", ParamsToPublish)  ──►  [ Azure Service Bus: ReconQueue ]   (durable)
        Publisher.cs: serialize→bytes→ServiceBusMessage{MessageId}→CreateSender→SendMessageAsync
        ▼
 3. ReconManagerService : BackgroundService  consumes ReconQueue            (⚠ AddHostedService commented out)
        • report status to JobStatusQueue
        • Writer.WriteAsync(ReconWorkflowModel)  ──►  [ Channel<ReconWorkflowModel> ]   (in-proc)
        ▼
 4. ReconWorkflowManager : BackgroundService  reads the channel (state machine)
        • Start → AIMatch → Finalize, each step published to its own queue
        ▼
 5. StartActionService / AIMatchActionService / FInalService  do the work, update the DB
        • each step:  IReconNotificationHubService.SendToUser(userId, msg)
        ▼
 6. ReconNotificationHubService → IHubContext<NotificationHub>
        → Clients.User(userId).SendAsync("ReceiveMessage", payload)  ──►  Browser (SignalR /client)
                  "Start in progress" → "AI Match done" → "Completed"
```

The files behind each box (all from Part 07):

| Box | File |
|---|---|
| Publish to queue | [Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs) / [IPublisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Interface/IPublisher.cs) |
| Consume `ReconQueue`, bridge to channel | [ReconManagerService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/ReconManagerService.cs) |
| Orchestrate Start→AIMatch→Finalize | [ReconWorkflowManager.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/ReconWorkflowManager.cs) |
| Do a step + notify | [StartActionService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/ActionServices/StartActionService.cs) |
| App-facing push wrapper | [ReconNotificationHubService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/ReconNotificationHubService.cs) |
| The hub clients connect to | [NotificationHub.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/NotificationHub.cs) |
| Channels + (disabled) worker wiring | [ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs) |
| Service Bus client + SignalR + auth | [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) |

**The key contrast with Flow A:** the user's HTTP request returns at step 2 in milliseconds; steps 3–6 run on
**background workers** over the following minutes, and the browser learns about each transition through a
**server→client push**, not by polling. The connection that carries those pushes was authenticated via the
`?access_token=` query-string handshake (Part 07 §07.12, Part 08 §08.5) and addressed by the user's `sub`
claim (`Clients.User(userId)`).

**Today's caveat (Part 07 §07.8 / Part 09 §09.2):** because every `AddHostedService<…>` is commented out, a
message published to `ReconQueue` **sits there with no consumer**. Turning the pipeline on is a one-file wiring
change in `ServiceCollectionExtension.cs` — uncomment the worker registrations.

---

## 10.4 The `ResponseModel<T>` envelope

Both flows return `ResponseModel<T>` — the API's universal response shape, carrying the data plus paging
metadata so any grid can render and page uniformly:

```csharp
public class ResponseModel<T>
{
    public int  Page       { get; set; }   // current page index
    public int  PageCount  { get; set; }   // total pages
    public int  PageSize   { get; set; }   // rows per page
    public int  TotalCount { get; set; }   // total rows across all pages
    public ...  returnData  { get; set; }  // the actual page of T (DTOs)
}
```

One convention, every list endpoint — that consistency is why the SPA's grid component is reusable across
breaks, currencies, snapshots, and more. (Pagination is also the read-scaling lever from Part 09 §09.7.)

---

## 10.5 "If you change X, what files do you touch?"

A practical map for the four most common extensions. Each follows the dependency direction Api→Services→
Infrastructure→Core (Part 06).

### 1. Add a new endpoint to an existing feature

1. Add an action method to the controller, e.g.
   [BreaksController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/BreaksController.cs) — `[HttpGet("…")]`,
   parse input, delegate to the service.
2. Add the method to the **service interface** (`Services/Interface/IBreaksService.cs`) and **implement** it in
   [BreaksService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/BreaksService.cs).
3. If it needs new data access, add it to the **repository interface** (`Core/IRepositories/IBreaksRepository.cs`)
   and **implement** it in the Infrastructure repository.
4. Return `ResponseModel<SomeDTO>`; add the DTO to `Core/DTOs` if it's new.
   *No DI changes* — the controller/service/repo are already registered.

### 2. Add a new entity (+ repo + service + DI)

1. **Core/Entities** — add the entity class (consider `: BaseEntity` for audit columns, Part 05).
2. **Infrastructure/Data** — add a `DbSet<NewEntity>` to
   [CashTraxContext.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Data/CashTraxContext.cs)
   (and configure mapping in `OnModelCreating` if needed); create a **migration**
   (`dotnet ef migrations add …`) or update the DB-first scaffold.
3. **Core/IRepositories** — add `INewEntityRepository`; **Infrastructure/Repositories** — implement it
   (often `: Repository<NewEntity>`).
4. **Services/Interface** + **Services** — add `INewEntityService` and its implementation.
5. **Core/DTOs** + **Services/Mapper** — add the DTO and AutoMapper profile.
6. **ServiceCollectionExtension.cs** — register both pairs:
   `AddTransient<INewEntityRepository, NewEntityRepository>()` and `AddTransient<INewEntityService, NewEntityService>()`.
7. **A controller** — new or existing — to expose it.

### 3. Add a new queue message type / background job

1. **Core/DTOs** (or `Services/MQPubSub`) — define the message payload type.
2. **Publisher** — publish it via `IPublisher.PublishAsync(queueName, payload)`
   ([Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs)); the queue name comes
   from Key Vault (`_secretService.GetSecret("…Queue")`).
3. **A new `BackgroundService` worker** in `Services/MQPubSub/ActionServices` — create a
   `ServiceBusProcessor` for the queue, handle `ProcessMessageAsync` (deserialize → work in a **DI scope** →
   `CompleteMessageAsync`), and `ProcessErrorAsync` (Part 07 §07.7).
4. **ServiceCollectionExtension.cs** — `services.AddHostedService<NewWorker>()` (and the queue must exist in
   Service Bus).

### 4. Add a new SignalR (server→client) message

1. **ReconNotificationHubService** — add an intent-named method that calls
   `_hubContext.Clients.User(...)/Group(...).SendAsync("ReceiveMessage", payload)`
   ([ReconNotificationHubService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/ReconNotificationHubService.cs)).
   Keep the `"ReceiveMessage"` contract name the Vue client subscribes to.
2. **Caller** — a worker or controller injects `IReconNotificationHubService` (open a DI **scope** if the
   caller is a singleton/worker, Part 07 §07.8) and calls it.
3. **Frontend** — handle the new payload shape in the `ReceiveMessage` subscription. *No server DI changes* —
   the hub service is already registered.

---

## 10.6 Consolidated glossary

*(Expanded from Part 00 §4. Domain nouns are marked **(domain)**; everything else is engineering.)*

- **Assembly** — a compiled `.dll`/`.exe`. Each project (Api, Services, Infrastructure, Core, FileInterface)
  compiles to one. (Part 02)
- **Entity** — a C# class mapped to a database table, in `Core/Entities`; often inherits `BaseEntity` for audit
  columns. (Part 05)
- **DTO (Data Transfer Object)** — a class shaped for the wire, decoupled from entities so the DB schema never
  leaks to clients (e.g. `BreakTransactionDTO`). (Part 06)
- **Repository** — an object hiding "how to read/write the database" behind an interface (`IBreaksRepository`).
  (Part 05/06)
- **Service** — a class holding business logic; orchestrates repositories/other services (`BreaksService`).
  (Part 06)
- **DI (Dependency Injection)** — the framework constructs objects and supplies their dependencies; wiring
  lives in `ServiceCollectionExtension.cs`/`Program.cs`. (Part 04)
- **Lifetime** — how long a DI instance lives: **Singleton** (one for the app), **Scoped** (one per request),
  **Transient** (one per resolution). A singleton must not capture a scoped service (**captive dependency**).
  (Part 04/07)
- **Middleware** — an ordered step in the HTTP pipeline (HTTPS, routing, CORS, auth, error handling). Order is
  behavior. (Part 04/08)
- **Hub (SignalR)** — a server object clients hold a persistent connection to, enabling **server→client** calls
  (`NotificationHub` at `/client`). (Part 07)
- **Backplane** — shared infrastructure (Azure SignalR / Redis) that lets SignalR messages cross multiple API
  instances; without it self-hosted SignalR can't scale out. (Part 09)
- **Queue / Topic (Service Bus)** — durable async messaging. **Queue**: one message → one consumer (competing
  consumers). **Topic**: one message → every subscription. This app uses queues. (Part 07)
- **Channel (`Channel<T>`)** — an in-process, in-memory producer/consumer pipe; fast but lost on restart and
  not shared across instances. (Part 07/09)
- **Hosted service / `BackgroundService`** — an object the host runs for the app's lifetime
  (`StartAsync`/`ExecuteAsync`/`StopAsync`); used for queue/channel workers. (Part 07)
- **Idempotency** — processing the same message twice yields the same end state; required because Service Bus
  is **at-least-once**. (Part 07/09)
- **At-least-once delivery** — the broker re-delivers until a message is settled; may duplicate, never loses.
  (Part 09)
- **AsNoTracking** — an EF query that doesn't track entities for changes — faster for read-only queries.
  (Part 05)
- **IQueryable vs IEnumerable** — `IQueryable` (with `Expression<Func>`) translates to SQL; `IEnumerable`/plain
  `Func` runs in memory (client-side evaluation). (Part 03/05)
- **Change tracking / `SaveChanges`** — EF records entity modifications; `SaveChanges` commits them in one
  implicit transaction. (Part 05)
- **Claim** — a key/value fact about the authenticated user inside a JWT (`sub`, `scp`, `tfp`). (Part 08)
- **Scope (`scp`)** — an OAuth permission the token was granted (here, `user_impersonation`). (Part 08)
- **JWT / B2C** — a signed JSON token issued by Azure AD B2C; validated per request → stateless auth. (Part 08)
- **CORS** — browser rule controlling which web origins may call the API; here an explicit allow-list with
  `AllowCredentials` for SignalR. (Part 08)
- **ResponseModel\<T\>** — the API's universal envelope: paging metadata + `returnData`. (§10.4)
- **Snapshot (domain)** — a frozen, point-in-time copy of the ledgers a recon ran against; reproducible &
  auditable. (Part 09)
- **Ledger / Adjustment ledger (domain)** — the record of cash/custody positions; adjustments record manual
  corrections.
- **Break (domain)** — a record that did **not** reconcile and needs human/AI resolution.
- **Match (domain)** — a pairing of records from two ledgers that *do* reconcile (incl. the AI-match step).

---

## 10.7 Cheat sheet — concept → file

| Concept | Primary file | Part |
|---|---|---|
| Host, middleware order, DI root | [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) | 04, 08 |
| Interface→impl DI wiring | [ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs) | 04, 06, 07 |
| Controller / routing / model binding | [BreaksController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/BreaksController.cs) | 04, 10 |
| Service / business orchestration | [BreaksService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/BreaksService.cs) | 06, 10 |
| Generic repository, LINQ, AsNoTracking | [Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs) | 03, 05 |
| Repository contract (Func vs Expression) | [IRepository.cs](../../CashTrax.Recon/CashTrax.Recon.Core/IRepositories/Base/IRepository.cs) | 03, 05 |
| DbContext / DbSets | [CashTraxContext.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Data/CashTraxContext.cs) | 05 |
| Entity base / audit columns | [BaseEntity.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/BaseEntity.cs) | 01, 05 |
| Service Bus publisher (idempotency hook) | [Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs) | 07, 09 |
| Queue consumer / worker | [ReconManagerService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/ReconManagerService.cs) | 07 |
| Workflow orchestration (state machine) | [ReconWorkflowManager.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/ReconWorkflowManager.cs) | 07 |
| SignalR hub (server→client) | [NotificationHub.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/NotificationHub.cs) | 07 |
| App-facing push wrapper | [ReconNotificationHubService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/ReconNotificationHubService.cs) | 07 |
| JWT/B2C auth, dev handler | [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) (auth block) | 08 |
| Secret cache | [SecretService.cs](../../CashTrax.Recon/CashTrax.Recon.Core/SecretService.cs) | 08 |
| Blob helpers / static secret access | [AzureHelper.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Helpers/AzureHelper.cs) | 08 |
| Centralized error handling (disabled) | [ExceptionHandlingMiddleware.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Middleware/ExceptionHandlingMiddleware.cs) | 04, 08 |
| CI/CD | [azure-pipelines.yml](../../azure-pipelines.yml) | 09 |

---

## 10.8 The recurring "smells" — one place to remember them

Across the whole curriculum, the same handful of real issues kept appearing. Internalize these as the things to
fix (or at least not copy):

| Smell | Where | Fix |
|---|---|---|
| `throw ex;` (resets stack trace) | `AzureHelper`, several services | bare `throw;` (Part 01/05/08) |
| `Func<T,bool>` predicate → client-side eval | `Repository.GetQueryableList` | `Expression<Func<T,bool>>` (Part 03/05/09) |
| Sync-over-async (`.GetAwaiter().GetResult()`/`.Result`) | `Publisher.Publish`, `WebSocketManager` | make callers `async`, use `…Async` (Part 03/07) |
| Every `AddHostedService<…>` commented out | `ServiceCollectionExtension.cs` | uncomment to enable the pipeline (Part 07/09/10) |
| Exception middleware commented out | `Program.cs` | re-enable (guard `Response.HasStarted`) (Part 08) |
| Client secret unlocks Key Vault | `Program.cs` bootstrap | `DefaultAzureCredential`/Managed Identity (Part 08/09) |
| `DevAuthHandler` fail-open auth | `Program.cs` | gate on `#if DEBUG`; never ship `Development` (Part 08/09) |
| Self-hosted SignalR can't scale out | `AddSignalR` | Azure SignalR / Redis backplane (Part 07/09) |
| Dual JSON libs (Newtonsoft + System.Text.Json) | controllers vs framework | one serializer per boundary (Part 02/06/07) |
| Dual logging stacks (Serilog + log4net) | `.csproj` | consolidate on Serilog (Part 08) |
| `MessageId = Guid.NewGuid()` per send | `Publisher` | derive from job id for real dedup (Part 07/09) |

None of these are catastrophes in isolation — but knowing them is the difference between *reading* this code
and *understanding* it.

---

## 10.9 Where to go next (official docs)

- **C# language** — Microsoft C# guide: <https://learn.microsoft.com/dotnet/csharp/>
- **.NET fundamentals** — <https://learn.microsoft.com/dotnet/fundamentals/>
- **ASP.NET Core** (hosting, middleware, DI, controllers) — <https://learn.microsoft.com/aspnet/core/>
- **Dependency injection** — <https://learn.microsoft.com/dotnet/core/extensions/dependency-injection>
- **EF Core** (DbContext, querying, tracking, migrations) — <https://learn.microsoft.com/ef/core/>
- **SignalR** — <https://learn.microsoft.com/aspnet/core/signalr/introduction>
- **Azure Service Bus** — <https://learn.microsoft.com/azure/service-bus-messaging/>
- **System.Threading.Channels** — <https://learn.microsoft.com/dotnet/core/extensions/channels>
- **Azure AD B2C** — <https://learn.microsoft.com/azure/active-directory-b2c/>
- **Azure Key Vault** + **Managed Identity** — <https://learn.microsoft.com/azure/key-vault/> ·
  <https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/>
- **Serilog** — <https://github.com/serilog/serilog/wiki> · **OpenTelemetry .NET** —
  <https://opentelemetry.io/docs/languages/net/>
- **Resilience (Polly / `Microsoft.Extensions.Http.Resilience`)** —
  <https://learn.microsoft.com/dotnet/core/resilience/>

---

## 10.10 Check yourself

1. List the four layers a request crosses and the one file you'd open in each to understand a feature like
   "Cash Breaks."
2. In Flow A, *where* does authentication/authorization happen relative to your controller code, and what is
   the consequence for an anonymous request?
3. Two different JSON serializers touch one `GetCashBreaks` request. Which runs where, and why is that worth
   remembering?
4. In Flow B, the HTTP request returns in milliseconds but the work takes minutes. How does the user ever see
   the result, and what currently prevents the workflow from running at all?
5. What is the `ResponseModel<T>` envelope and why does every list endpoint use it?
6. You're adding a brand-new entity with its own table and API. Name the files/layers you must touch, in
   dependency order.
7. Pick three "recurring smells" from §10.8 and give the one-line fix for each.

<details><summary>Answers</summary>

1. **Api** (`BreaksController.cs`) → **Services** (`BreaksService.cs` / `IBreaksService`) → **Infrastructure**
   (`BreaksRepository.cs` + `CashTraxContext.cs`) → **Core** (`BreakTransactionDTO` / entities). Read them in
   that order.
2. It happens in **middleware** (`UseAuthentication`/`UseAuthorization` in `Program.cs`) *before* the action
   runs, gated by `[Authorize]` on the controller. An anonymous request is rejected with **401** before any
   controller code executes.
3. The controller parses the inbound `?model=` query-string JSON with **Newtonsoft** (`JsonConvert`); the
   framework serializes the response with **System.Text.Json** (plus `UtcDateTimeConverter`). Different
   defaults on the two halves can cause subtle date/null differences.
4. A SignalR push (`Clients.User(userId).SendAsync("ReceiveMessage", …)`) notifies the browser as each worker
   step completes. Today nothing runs because **every `AddHostedService<…>` is commented out** in
   `ServiceCollectionExtension.cs`, so messages published to the queue have no consumer.
5. A universal response wrapper carrying `Page/PageCount/PageSize/TotalCount` + `returnData`. Every list
   endpoint returns it so the SPA's grid can page and render uniformly.
6. Core/Entities (entity) → Infrastructure/Data (`DbSet` + migration) → Core/IRepositories + Infrastructure/
   Repositories (repo) → Services/Interface + Services (service) → Core/DTOs + Services/Mapper (DTO+profile) →
   `ServiceCollectionExtension.cs` (register both pairs) → a controller.
7. Any three, e.g.: `throw ex;` → use bare `throw;`; `Func<T,bool>` predicate → `Expression<Func<T,bool>>`;
   commented-out `AddHostedService<…>` → uncomment to enable workers; `DefaultAzureCredential` instead of the
   client secret for Key Vault; add a SignalR backplane before scaling out.
</details>

---

*End of the core curriculum (Parts 00–10).* Optional deeper dives — **11 Testing**, **12 File ingestion**,
**13 Domain deep-dive** — have ready-to-use prompts in
[PROMPTS-FOR-OTHER-AGENTS.md](PROMPTS-FOR-OTHER-AGENTS.md). You now have the full mental model: the layers, the
request lifecycle, the async pipeline, the cross-cutting concerns, and the design trade-offs — enough to read,
navigate, and extend `CashTrax.Recon` with confidence.
