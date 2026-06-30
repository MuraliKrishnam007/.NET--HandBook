# Part 09 — System Design Concepts (taught through OCM_RECON)

> Goal: step back from individual classes and learn the **transferable** principles you'd use to design *any*
> backend at scale — statelessness, horizontal scaling, queues and load-leveling, idempotency and delivery
> guarantees, consistency, caching, resilience, observability, and deployment — using `CashTrax.Recon` as the
> worked example. For each concept we **define it from first principles**, then show **how this system does (or
> should) embody it**, and we're honest about the gaps and frame them as "what you'd improve."

← Back: [Part 08 — Security, Config & Cross-cutting Concerns](08-security-config-crosscutting.md) · Next: [Part 10 — End-to-End Walkthroughs & Glossary](10-end-to-end-walkthroughs.md)

---

## 09.1 How to read this part

Parts 01–08 were *bottom-up*: language → runtime → web → data → architecture → messaging → security. This part
is *top-down*: it asks "if you had to run this for thousands of reconciliations a day across many users, what
properties must the system have, and where does this codebase already have them or fall short?" Code snippets
are sparse here on purpose; the currency is **diagrams** and **trade-off tables**. Everything references the
real wiring you've already seen in [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs),
[ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs),
[Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs),
[NotificationHub.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/NotificationHub.cs), and
[Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs).

---

## 09.2 Architecture style: what *kind* of system is this?

The first design question about any system is its **shape**. The common options:

| Style | One sentence | Pros | Cons |
|---|---|---|---|
| **Layered monolith** | one deployable, internally split into layers | simple to build/deploy/debug; one transaction scope | one big blast radius; scale the whole thing or nothing |
| **Modular monolith** | one deployable, hard module boundaries inside | monolith simplicity + clean seams; easy to later split | discipline required; still one process to scale |
| **Microservices** | many small independently-deployed services | independent scale & deploy; team autonomy | network complexity, distributed transactions, ops cost |

`CashTrax.Recon` is a **layered monolith with an asynchronous worker tier and one external service
dependency**. Concretely:

```
        ┌─────────────────────────────────────────────────────────────┐
        │  CashTrax.Recon.Api  (ONE deployable: Linux container)        │
        │                                                               │
        │   REST controllers  ─┐                                        │
        │   SignalR hub /client │  same process, same DI container      │
        │   BackgroundService   │  (workers are *registered here*,       │
        │   workers (queue/chan)┘   though currently commented out)      │
        └───────────┬───────────────────────────┬──────────────────────┘
                    │ HttpClient (JobServiceClient)│ ServiceBus / SQL
                    ▼                              ▼
            ┌───────────────┐            ┌──────────────────────────┐
            │  Job Service   │            │ Azure SQL  +  Service Bus │
            │  (separate API)│            │ (system of record + bus)  │
            └───────────────┘            └──────────────────────────┘
```

- It's a **monolith** because the API, the SignalR hub, and *all* the background workers live in one process
  and one DI container (the `AddHostedService<…>` lines in `ServiceCollectionExtension.cs` register workers
  *inside the API host* — Part 07 §07.8).
- It has a **worker tier** because long jobs are meant to run on `BackgroundService`s fed by Service Bus,
  decoupled from HTTP (Part 07).
- It already talks to **one external microservice** — a separate **Job Service** reached over HTTP via
  `AddHttpClient<IJobServiceClient, JobServiceClient>()` in `ServiceCollectionExtension.cs`. So it's a monolith
  *trending* toward a small distributed system.

**Design judgment:** a layered monolith is the *right* default for a domain this cohesive — you get one
transaction boundary (Part 05) and trivial deployment. The watch-out is that the worker tier is **co-hosted**
with the API: a runaway recon job competes for the same CPU/memory/thread-pool as live HTTP requests. The
natural evolution (Part 07's commented-out pipeline made real) is to host the workers as a **separate
deployable** that shares the queue and DB — turning the worker tier into its own scalable unit without a full
microservices rewrite.

---

## 09.3 Statelessness & horizontal scaling

**Vertical scaling** = a bigger box (more CPU/RAM). It's simple but capped and a single point of failure.
**Horizontal scaling** = *more* boxes behind a load balancer. It's effectively unbounded and fault-tolerant —
**but only if each instance is stateless**, i.e. holds no request-specific state that another instance would
need. Any request can then land on any instance.

```
                         ┌─────────► API instance #1 ┐
   Load Balancer ───────►├─────────► API instance #2 ┤───► shared SQL / Service Bus
   (round-robin)         └─────────► API instance #3 ┘
```

Where does this app stand? Mostly stateless, with **three** specific things that complicate scale-out:

| In-memory state | Scales out cleanly? | Why / what breaks |
|---|---|---|
| **Auth** (JWT validated per request, Part 08) | ✅ Yes | the token is self-contained; no server session to share |
| **`SecretService` cache** (Part 08 §08.7) | ✅ Yes (benign duplication) | each instance loads its own copy from Key Vault at startup; identical, just N× the fetch |
| **`MemoryCache`** (`AddMemoryCache`) | ⚠️ Per-instance | each instance has its *own* cache → cache hit ratio drops with N; invalidation on one instance doesn't reach others |
| **`Channel<T>` pipelines** (Part 07 §07.9) | ❌ No | an in-memory queue lives in *one* process; items written on instance A are invisible to instance B |
| **SignalR groups/connections** (Part 07 §07.11) | ❌ No | connection→group maps live in *one* process's memory |

The first two are why JWT auth was a deliberate choice (Part 08 §08.3): **stateless auth is what makes
horizontal scale-out possible at all**. The last two are the real scale-out blockers:

- **In-process Channels** are fine *because the workers that read them run in the same process as the writer*.
  If you split the worker tier off (§09.2) you must replace cross-process channel hops with Service Bus hops.
- **SignalR self-hosting** is the headline problem (next section).

### The SignalR backplane problem

Self-hosted SignalR (the app calls `AddSignalR`, **not** `AddAzureSignalR` — Part 07 §07.11) keeps every
connection and group **in the memory of the instance that accepted it**. Now scale to two instances:

```
   User Alice's browser ──WS──► API #1   (Alice's connection lives in #1's memory)

   Worker finishes Alice's recon on ──► API #2
   API #2 calls Clients.User("alice").SendAsync(...)
        └─ but #2 has NO connection for Alice → the message goes nowhere. Alice never updates.
```

The fix is a **backplane**: a shared layer every instance publishes to and subscribes from, so a message sent
on #2 reaches Alice's connection on #1. Two standard options:

| Backplane | How | Trade-off |
|---|---|---|
| **Azure SignalR Service** | `AddAzureSignalR()`; Azure holds the connections, your instances stay stateless | managed, scales to 100k+ connections; costs money; the package is *already referenced* in the `.csproj` |
| **Redis backplane** | `AddStackExchangeRedis()`; instances pub/sub messages through Redis | cheaper, self-managed; you still terminate WebSockets on your instances |

The same in-memory limitation afflicts the legacy raw `WebSocketManager` (a singleton holding a
`ConcurrentDictionary<string, WebSocket>` — Part 07 §07.13), which has *no* backplane option at all. **Design
recommendation:** before running more than one API instance, switch to `AddAzureSignalR()` (the dependency is
already there) or add a Redis backplane, and finish migrating off raw WebSockets.

---

## 09.4 Asynchronous processing & queues (load leveling)

The single most important scaling tool in this system is the **queue** (Azure Service Bus, Part 07). Three
design properties it buys you:

- **Decoupling** — producers (controllers) and consumers (workers) don't know about each other; either can be
  deployed, scaled, or restarted independently.
- **Load leveling** — a spike of 500 recon requests in one second doesn't hit the workers as a spike; it fills
  the queue, and the workers drain it at their **own steady rate**. The queue is a shock absorber.

```
   bursty arrivals          steady processing
   ▮▮▮▮▮▮▮▮  ──►  [ ServiceBus queue ]  ──►  worker (one at a time)  ──►  DB
   (peak 500/s)        (buffers)            MaxConcurrentCalls = 1
```

- **Competing consumers** — put N workers on the same queue and Service Bus hands each message to exactly one
  of them, automatically spreading load. This is *the* horizontal-scaling lever for the worker tier: scale by
  adding workers, no code change.

> **A real tension in this repo:** `ReconManagerService` sets `MaxConcurrentCalls = 1` (Part 07 §07.7) because
> recon steps mutate shared state and must run in order. That's correct for *one* recon, but it also means a
> single worker processes recons strictly serially. To scale throughput you'd partition — e.g. one queue (or
> session) per legal-entity/recon-id so independent recons run in parallel while each recon stays ordered.
> Service Bus **sessions** give exactly this: ordered processing *within* a session, parallelism *across*
> sessions.

**Retry/backoff** is built into the transport: the `ServiceBusClient` is configured with exponential retry
(`MaxRetries = 3`, `Delay = 2s`, `MaxDelay = 30s` — Part 07 §07.5), so transient blips are absorbed before an
exception ever surfaces. **Dead-letter queues** catch poison messages that fail repeatedly, so one bad message
can't block the queue forever.

---

## 09.5 Delivery guarantees & idempotency

Distributed messaging forces a choice nobody escapes:

| Guarantee | Meaning | Cost |
|---|---|---|
| **At-most-once** | every message delivered 0 or 1 times | simple, but you can silently **lose** work |
| **At-least-once** | delivered 1+ times (may **duplicate**) | no loss, but consumers must tolerate repeats |
| **Exactly-once** | delivered precisely once | not truly achievable across a network/process boundary |

Azure Service Bus is **at-least-once**: it re-delivers a message until the consumer *settles* it
(`CompleteMessageAsync`). If a worker crashes after doing the work but before completing the message, the
broker re-delivers and the work runs **again**. Therefore:

> **Consumers must be idempotent** — processing the same message twice must produce the same end state as
> processing it once. For reconciliation this is not optional: applying the same match or the same adjustment
> ledger twice would **double-count money**.

`Publisher.SendAsync` stamps each message with `MessageId = Guid.NewGuid()` (Part 07 §07.6), which is the
*hook* for idempotency — Service Bus duplicate-detection and consumer-side dedup both key off it. **The gap**
(flagged in Part 07 §07.15): a brand-new Guid on every publish means a re-published *logical* job looks like a
fresh message, so dedup never fires. The design fix is to **derive `MessageId` from the business identity**
(e.g. the recon job id + step), so a retry of the same logical step carries the same id and is recognized as a
duplicate. Belt-and-braces, the consumer should also guard with a persisted "have I already applied step X for
recon Y?" check before mutating the ledger.

---

## 09.6 Data & consistency

**SQL Server (Azure SQL) is the system of record** — the single source of truth (Part 05). Two consistency
concepts shape the design:

- **Transactional consistency (strong, local).** Each `SaveChanges`/`SaveChangesAsync` is one implicit
  transaction (Part 05): all changes in it commit together or not at all. Within a single request/worker step,
  the DB is strongly consistent.
- **Eventual consistency (across the async pipeline).** The instant a controller returns "recon queued"
  (Part 07 §07.14), the result does **not** yet exist. Workers produce it over the following seconds/minutes;
  meanwhile the **read** API may legitimately return a *stale* view ("in progress," partial breaks). The
  system is **eventually consistent**: given no new input, all replicas/views converge to the final state. The
  SignalR push exists precisely to tell the UI *when* convergence happened, so the user doesn't poll.

**CAP, framed for this app.** When a network partition separates the API from the DB or the bus, you choose
**C**onsistency or **A**vailability. This app implicitly favors **consistency** for writes (no DB → the recon
can't proceed; better to fail than to record wrong money) while the queue preserves **availability of intake**
(requests can still be *accepted* onto the bus and processed when the partition heals). That's a reasonable
posture for a financial system: never be *wrong*, even at the cost of being temporarily *slow*.

**Snapshots** appear throughout the domain (`SnapshotService`, `SnapshotRepository`) as **point-in-time
consistency**: a frozen copy of the ledgers a recon ran against, so the result is reproducible and auditable
even as the live data keeps changing. That's the financial-domain version of an immutable read view.

---

## 09.7 Performance & efficiency

Performance is mostly about **not doing unnecessary work**, especially at the data layer. The levers visible
in this codebase:

| Lever | Where | Effect |
|---|---|---|
| **`AsNoTracking()`** for reads | `Repository.GetAllAsync` / `GetQueryableList` (Part 05) | skips change-tracking overhead on read-only queries → less memory & CPU |
| **`HttpClientFactory`** (connection pooling) | `AddHttpClient<IJobServiceClient,…>` | reuses sockets to the Job Service → avoids port exhaustion |
| **`MemoryCache`** | `AddMemoryCache` | avoids recomputing/refetching hot data — *per instance* (§09.3) |
| **Pagination** | `ResponseModel<T>` carries `Page/PageSize/PageCount/TotalCount` (Part 10) | break lists return a page, not the whole table |

And the headline **anti-pattern to fix** (Parts 03 & 05): `GetQueryableList(Func<T,bool> condition, …)` takes
a plain **`Func`**, not an **`Expression<Func<…>>`**. EF can only translate *expression trees* to SQL; a plain
`Func` forces **client-side evaluation** — EF pulls rows into memory and filters them in C#. At small scale
it's invisible; at a million-row breaks table it's a table-scan-into-memory disaster. The fix is
`Expression<Func<T,bool>>` so the predicate becomes a `WHERE` clause in SQL.

The other classic to watch is the **N+1 query**: lazy-touching a navigation property inside a loop issues one
query per row. The cure is eager loading (`Include`, Part 05) or a projection that fetches everything in one
round-trip.

---

## 09.8 Resilience & reliability

A system at scale must assume *everything* fails sometimes. The patterns:

| Pattern | What it does | In this app |
|---|---|---|
| **Retries with backoff** | re-attempt transient failures, spacing attempts out | Service Bus `RetryOptions` (§09.4); `HttpClientFactory` can add Polly |
| **Timeouts** | don't wait forever on a dependency | SignalR `ClientTimeoutInterval = 60s`, `KeepAliveInterval = 30s` (Part 07) |
| **Circuit breaker** | after repeated failures, stop calling a sick dependency for a cooldown | *not present* — recommend Polly around `JobServiceClient` |
| **Graceful degradation** | lose a feature, not the system | e.g. if the bus is down, still serve reads |
| **Graceful shutdown** | finish/abandon in-flight work on stop | workers honor the `stoppingToken` + `StopProcessingAsync` (Part 07 §07.7) |
| **Health checks** | let the orchestrator know if an instance is alive/ready | *not present* — recommend `AddHealthChecks()` + `/health` |

Two honest gaps: there is **no circuit breaker** on the outbound `JobServiceClient` call (a failing Job Service
will be retried into the ground), and there are **no health-check endpoints**, so a load balancer / App Service
can't tell a wedged instance from a healthy one. Both are small additions: register `AddHealthChecks()` (DB +
Service Bus probes) and map `/health`; wrap the typed `HttpClient` with a Polly circuit-breaker/timeout policy.

---

## 09.9 Security at the design level

Security was Part 08; at the *design* level the principles are:

- **Defense in depth** — APIM in front, JWT validation, `[Authorize]` by default, HTTPS, Key Vault. No single
  control is the only thing standing between an attacker and the data.
- **Least privilege** — the biggest concrete improvement is **Managed Identity over the client secret** for
  Key Vault (Part 08 §08.7): the app should hold *no* long-lived secret at all. Grant each resource (SQL,
  Storage, Service Bus) only the scopes it needs.
- **Secret rotation** — Key Vault makes rotating the DB/Storage/bus keys a config change, not a redeploy.
- **Transport security** — TLS everywhere (`UseHttpsRedirection`; add HSTS).

The design smell to retire: the `DevAuthHandler` that unconditionally authenticates (Part 08 §08.6) — a single
misconfigured `ASPNETCORE_ENVIRONMENT` is a full bypass. At design level, that's a **fail-open** control; you
want everything security-related to **fail closed**.

---

## 09.10 Observability

You can't operate, debug, or capacity-plan a distributed system you can't see. The three pillars:

| Pillar | Question | State in this app |
|---|---|---|
| **Logs** | "what happened?" | ✅ Serilog → Console + Azure Blob, structured templates (Part 08 §08.11) |
| **Metrics** | "how much / how fast / how many errors?" | ❌ none (no request rate, queue depth, p99 latency) |
| **Traces** | "what was the path of *this one* request across services?" | ❌ none |

The acute gap is **no correlation across the async hops**. A single reconciliation flows
API → Service Bus → worker → Channel → worker → SignalR (Part 07 §07.14), but nothing carries a shared id
through those boundaries, so you cannot reconstruct "everything that happened for recon #42." The standard fix
is **OpenTelemetry**: generate a **trace id** at the edge, propagate it on the Service Bus message
(`ApplicationProperties`), restore it in each worker, and enrich every Serilog line with it
(`Enrich.FromLogContext`, already enabled, is the hook). Add metrics for **queue depth** (the early-warning
signal that consumers can't keep up) and **per-stage latency**. Without these, the first symptom of overload is
a user complaint, not a dashboard.

---

## 09.11 Deployment

The repo ships two Azure DevOps pipeline definitions —
[azure-pipelines.yml](../../azure-pipelines.yml) and [azure-pipelines-1.yml](../../azure-pipelines-1.yml) —
both triggered on the `develop` branch and both extending a shared template:

```yaml
trigger:
- develop
extends:
  template: dotnet-sonarqube-template.yml@buildTemplates
  parameters:
    sonarProjectKey: 'Cashtrax.Recon'        # (the other file uses 'CashTrax_OCM.Recon')
    appServiceName:  'cashtrax-recon'
    publishProfileVariable: 'Recon_PublishProfile'
```

What this tells you about the deployment design:

- **CI/CD is templated.** The actual build/test/scan/deploy steps live in a central `build-templates` repo;
  each service just supplies parameters. That's good practice — one place to fix the pipeline for every
  service.
- **Quality gate built in.** The template is a **SonarQube** template (`sonarProjectKey`), so static analysis
  runs on every build.
- **Target is an Azure App Service** (`appServiceName: cashtrax-recon`), deployed via a **publish profile**
  secret — and the app builds a **Linux container** (`<DockerDefaultTargetOS>Linux</DockerDefaultTargetOS>` in
  the `.csproj`, Part 02/08).
- **Two near-identical files** differing only in `sonarProjectKey` (`Cashtrax.Recon` vs `CashTrax_OCM.Recon`)
  is a smell — likely a fork/rename artifact. Consolidate to one to avoid drift.

Concepts to layer on (conceptual, not yet in the repo): **environments** (Dev/UAT/Prod — the `.csproj` already
references an `appsettings.UAT.json`), **config & secrets per environment** (different Key Vaults, §09.9), and
**blue-green / rolling deploys** (App Service deployment slots) so a release swaps in only after warm-up and
can roll back instantly.

---

## 09.12 A scaling narrative: "what if recon volume 10×'s?"

Design interviews and real incidents both ask the same thing: *where does it break first, and in what order do
you fix it?* Walk the request path and fix bottlenecks **in cost/impact order** — cheapest, highest-leverage
first:

```
 1. DATA LAYER first.  The breaks table is now 10× bigger.
    • Fix the Func→Expression client-eval bug (§09.7) so filtering happens in SQL.
    • Add indexes on the columns breaks are filtered/sorted by; ensure pagination is keyset-based.
    • Eliminate N+1s with Include/projections.
    →  This is usually 80% of the win and costs no new infrastructure.

 2. WORKER TIER next.  The queue backs up; recons finish late.
    • Turn on the commented-out hosted services (Part 07 §07.8) — a one-file wiring change.
    • Partition by recon/legal-entity (Service Bus sessions) so independent recons run in parallel
      while each stays ordered (§09.4). Scale out workers as competing consumers.
    • Split the worker tier into its own deployable so jobs don't starve HTTP (§09.2).

 3. REAL-TIME.  More users → more than one API instance is now required.
    • Add a SignalR backplane (Azure SignalR Service / Redis) so pushes cross instances (§09.3).
    • Finish migrating raw WebSockets → SignalR.

 4. READ SCALING.  Read traffic dominates.
    • Add read replicas / scale-out reads; make the per-instance MemoryCache a *shared* (Redis) cache
      with proper invalidation (§09.3, §09.7).

 5. DATA GROWTH.  The DB itself is the ceiling.
    • Archive/partition historical recons & snapshots; consider a separate analytics store.
    • Only now consider sharding — it's the most expensive, last-resort lever.

 Throughout:  add health checks + a circuit breaker (§09.8) and OpenTelemetry tracing/metrics (§09.10)
              FIRST, so you can *see* which bottleneck you actually hit instead of guessing.
```

The discipline: **measure, fix the cheapest high-impact bottleneck, measure again.** Don't reach for
microservices or sharding while an un-indexed query and a commented-out worker are the real limits.

---

## 09.13 Common pitfalls (design level)

- **Assuming the monolith is stateless when it isn't.** In-process `Channel<T>` pipelines and self-hosted
  SignalR groups are per-instance memory; they silently break the moment you run a second instance (§09.3).
  Audit *all* in-memory state before scaling out.
- **Co-hosting workers with the API.** A heavy recon competes with live HTTP for the same thread pool. Plan to
  split the worker tier (§09.2).
- **Treating at-least-once as exactly-once.** Service Bus *will* re-deliver; non-idempotent consumers
  double-apply ledgers/matches. Derive `MessageId` from the job and add consumer-side dedup (§09.5).
- **`MaxConcurrentCalls = 1` as the only concurrency model.** Correct for ordering, but caps throughput at one
  recon at a time. Partition with sessions to parallelize across recons (§09.4).
- **Client-side query evaluation at scale.** The `Func` predicate (§09.7) is fine in a demo and catastrophic
  on a 10× table. Use `Expression<Func<…>>`.
- **No backplane before multi-instance SignalR.** Pushes silently vanish for users on other instances (§09.3).
- **No observability across hops.** Logs without a correlation id can't reconstruct an async workflow; you're
  debugging blind (§09.10).
- **Fail-open security controls.** The dev auth handler authenticates unconditionally — design controls to
  fail *closed* (§09.9; Part 08 §08.6).
- **No health checks / circuit breaker.** The platform can't evict a wedged instance and a sick dependency
  gets retried to death (§09.8).
- **Duplicated pipeline files drifting apart.** Two `azure-pipelines*.yml` with different `sonarProjectKey`s
  will diverge; consolidate (§09.11).

---

## 09.14 Check yourself

1. Classify this system's architecture style and justify it. What's the one structural change that most
   improves its scalability without a microservices rewrite?
2. Define horizontal scaling and explain why **stateless JWT auth** is a precondition for it here.
3. The app calls `AddSignalR`, not `AddAzureSignalR`. Draw the failure that occurs with two API instances, and
   name two fixes.
4. What does a queue give you that a direct synchronous call doesn't? Define **load leveling** and **competing
   consumers**.
5. Service Bus is at-least-once. Why does that *force* idempotent consumers in a reconciliation system, and
   why doesn't `MessageId = Guid.NewGuid()` per send actually provide it?
6. Distinguish **transactional** consistency from **eventual** consistency in this app. Where does each live,
   and what role do **snapshots** play?
7. Why is `Func<T,bool>` instead of `Expression<Func<T,bool>>` in `GetQueryableList` a *design*-level (not just
   code-level) scaling problem?
8. Volume 10×'s. List, in order, the first three bottlenecks you'd attack and why that order.

<details><summary>Answers</summary>

1. A **layered monolith** with an async worker tier and one external (Job) service: API + hub + workers in one
   process/DI container, SQL+Service Bus as backing stores, `JobServiceClient` over HTTP. The highest-leverage
   change is **splitting the worker tier into its own deployable** sharing the queue and DB, so long jobs don't
   compete with HTTP and workers scale independently.
2. Horizontal scaling = running **more instances** behind a load balancer so any request hits any instance.
   It requires **no per-request server state**; because the JWT is self-contained and validated per request
   (no session store), any instance can serve any user — that's what makes scale-out possible.
3. With two instances, a user's WebSocket connection lives in instance A's memory; a worker on instance B
   calling `Clients.User(...)` finds no connection there, so the push vanishes. Fixes: **Azure SignalR
   Service** (`AddAzureSignalR`, package already referenced) or a **Redis backplane**.
4. A queue **decouples** producer and consumer and **buffers** bursts. *Load leveling*: a spike fills the queue
   and workers drain it at a steady rate instead of being overwhelmed. *Competing consumers*: N workers on one
   queue each get distinct messages, spreading load — the worker-tier scale lever.
5. Service Bus re-delivers until a message is settled, so a crash after work-but-before-settle reprocesses the
   message; in recon, double-applying a match/ledger double-counts money, so consumers **must** be idempotent.
   A fresh Guid per publish makes a re-published logical job look new, so duplicate-detection never matches —
   you'd derive the id from the job + step and add a consumer-side "already applied?" check.
6. **Transactional** consistency is strong and local — each `SaveChanges` commits atomically within one
   request/step. **Eventual** consistency spans the async pipeline — after "recon queued," reads are stale
   until workers converge the state (SignalR signals when). **Snapshots** freeze the ledgers a recon ran
   against (point-in-time consistency) for reproducibility/audit.
7. EF can only translate **expression trees** to SQL; a plain `Func` forces **client-side evaluation** — every
   row is loaded into memory and filtered in C#. It's invisible at demo scale but becomes a full
   table-scan-into-memory as data grows 10×, which is a scalability characteristic of the design, not just a
   local code nit.
8. (1) **Data layer** — fix the Func→Expression client-eval bug, add indexes, kill N+1s, keyset pagination
   (cheapest, biggest win, no new infra). (2) **Worker tier** — enable the commented-out workers, partition
   with sessions, scale competing consumers, split off the tier. (3) **Real-time** — add a SignalR backplane so
   multiple instances can push. Order = cheapest/highest-impact first; instrument with health checks + tracing
   throughout so you fix the *actual* bottleneck.
</details>

---

Next: **[Part 10 — End-to-End Walkthroughs & Glossary](10-end-to-end-walkthroughs.md)** — two complete request
traces (a synchronous read and the asynchronous recon workflow), a "if you change X, what files do you touch"
guide, the consolidated glossary, a concept→file cheat sheet, and where to go next.
