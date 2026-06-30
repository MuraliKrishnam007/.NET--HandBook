# Prompts for Other Agents — Generating Parts 03–10

> The full curriculum can't be written in one pass. Parts **00, 01, 02** are already written
> (the master index, C# fundamentals, and the .NET platform). This file contains **ready-to-paste prompts**
> to produce the remaining parts **03–10** in the *same style and quality*.
>
> **How to use:** open a new agent/session **with this repository as the working directory**, paste the
> SHARED STYLE CONTRACT below, then paste **one** part-prompt. Do them in order (later parts reference
> earlier ones). After each is written, update the status table in
> [00-LEARNING-PATH.md](00-LEARNING-PATH.md) to ✅.

---

## SHARED STYLE CONTRACT (paste this first, every time)

```
You are writing one part of a teaching curriculum for the CashTrax.Recon project
(a .NET 10 layered/Clean-Architecture cash-reconciliation Web API). Parts 00, 01, and 02
already exist under docs/learning/ — read them first so your part matches their voice,
depth, and conventions, and so you don't repeat what they already cover.

NON-NEGOTIABLE RULES:
1. Teach from first principles — assume the reader knows nothing — but stay concise and dense.
2. GROUND EVERY CONCEPT IN THIS REPO'S REAL CODE. Before writing, READ the actual files listed
   in the prompt (and any others you need). Quote real snippets and link files with relative
   markdown links of the form ../../CashTrax.Recon/<path> (clickable from docs/learning/).
   Do NOT invent code that isn't in the repo. If you reference a file, you must have opened it.
3. Follow the exact document template used by Part 01/02:
   - Title "# Part NN — <Title>", a one-line goal blockquote, and Back/Next nav links.
   - Numbered sections (NN.1, NN.2, ...).
   - Tables for comparisons; fenced ```csharp blocks for code.
   - A "Common pitfalls" treatment, calling out real issues in THIS codebase where they exist
     (e.g. the `throw ex;` anti-pattern, the captive-dependency risk, dual JSON libraries,
     the commented-out hosted services / exception middleware).
   - End with a "## NN.x Check yourself" section: 5-7 questions plus a <details> answers block.
4. Cross-link to other parts by filename (e.g. "see Part 05") so the curriculum stays connected.
5. Write the file to docs/learning/<the-filename-given>. Then update the status row in
   docs/learning/00-LEARNING-PATH.md to ✅.
6. Be technically correct for .NET 10 / C# 13+. Prefer modern idioms. When you point out a flaw
   in the repo, also show the correct version.

Confirm you've read Parts 00-02 and the listed files, then write the part in full.
```

---

## PROMPT — Part 03: Advanced C# (`03-csharp-advanced.md`)

```
Write docs/learning/03-csharp-advanced.md — "Part 03 — Advanced C#: Generics, LINQ, async/await,
Delegates, Nullable".

READ FIRST (real files to ground every section):
- CashTrax.Recon/CashTrax.Recon.Core/IRepositories/Base/IRepository.cs   (generics + delegates)
- CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs  (generic class, LINQ, async, IQueryable)
- CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs   (async, generic method, await using, CancellationToken)
- CashTrax.Recon.Api/Program.cs   (async Main, await foreach, Task.WhenAll, lambdas, object initializers)
- CashTrax.Recon.Api/CashTrax.Recon.Api.csproj   (Nullable enable)

COVER, each grounded in the above:
- Generics: `Repository<T> : IRepository<T> where T : class`; generic methods like
  `DeleteByIdsAsync<T>(...)`; constraints (`where T : class`); WHY generics (one repository for all
  entities, type safety, no casting). Explain the questionable nested generic re-declaration
  `UpdateRangeAsyncs<T>` shadowing the class `T` and why that's confusing.
- Delegates & lambdas: `Func<T,bool>`, `Func<T,object>`, `params Expression<Func<T,object>>[]`, the
  difference between a delegate (`Func`) and an Expression tree (`Expression<Func<...>>`) — crucial:
  EF translates Expression trees to SQL, but plain Func runs in memory. Tie this to the real bug risk
  in `GetQueryableList(Func<T,bool> condition, ...)` which forces client-side evaluation (it takes
  Func, not Expression) — explain the performance consequence and the fix (Expression<Func<T,bool>>).
- Events (brief): where the JwtBearerEvents (OnMessageReceived/OnTokenValidated) in Program.cs act as
  event-style callbacks.
- LINQ: `Where`, `Select`, `FirstOrDefault`, `Any`, `Distinct`, `Single`, method vs query syntax;
  deferred execution; `AsNoTracking` interplay; the real LINQ in Repository.cs and Program.cs
  (`secretNames.Select(async name => ...)`).
- async/await deeply: Task vs Task<T> vs void; the state-machine mental model; `await`; `Task.WhenAll`
  for parallel secret loading; ConfigureAwait; CancellationToken; `await using` / IAsyncDisposable.
  CALL OUT the sync-over-async anti-pattern in Publisher.cs:
  `Publish(...) => PublishAsync(...).GetAwaiter().GetResult();` — explain deadlock/thread-starvation risk
  and when it's (barely) acceptable.
- Nullable reference types (because Nullable=enable): string vs string?, the `!` null-forgiving operator
  used in Repository.cs (`FindPrimaryKey()!`), and `?.`/`??` recap from Part 01.
- Other modern features actually present: records (if any DTOs use them — check), pattern matching,
  object/collection initializers, string interpolation, `using` declarations, tuples.

Follow the SHARED STYLE CONTRACT. End with Check-yourself questions, including one on
Func vs Expression<Func> and one on sync-over-async.
```

---

## PROMPT — Part 04: ASP.NET Core Web API (`04-aspnet-core-web-api.md`)

```
Write docs/learning/04-aspnet-core-web-api.md — "Part 04 — ASP.NET Core Web API: Hosting, Middleware,
Controllers, Routing, DI".

READ FIRST:
- CashTrax.Recon.Api/Program.cs   (hosting model, middleware order, MapControllers, MapHub)
- CashTrax.Recon.Api/ServiceCollectionExtension.cs   (DI registration patterns + lifetimes)
- CashTrax.Recon.Api/Controllers/BreaksController.cs   (the simplest controller — use as the spine)
- 2-3 more controllers for variety (ReconController.cs, ExportController.cs, GroupBreaksController.cs)
- CashTrax.Recon.Api/Middleware/ExceptionHandlingMiddleware.cs

COVER:
- The hosting model recap (point to Part 02) and the request lifecycle end to end.
- The MIDDLEWARE PIPELINE in depth: what middleware is, the RequestDelegate `_next` chain shown in
  ExceptionHandlingMiddleware.cs, and WHY ORDER MATTERS in Program.cs
  (UseRouting → UseCors → UseAuthentication → UseAuthorization → UseWebSockets → MapHub → MapControllers).
  Note the middleware class is named `ExceptionMiddleware` but the file is ExceptionHandlingMiddleware.cs
  AND it is COMMENTED OUT in Program.cs (the #region "custom logger" block) — explain the consequence:
  unhandled exceptions are NOT centrally formatted right now.
- Controllers & actions: `[ApiController]`, `[Route("api/[controller]")]`, `[HttpGet("AllBreaks")]`,
  `ControllerBase`, returning `ActionResult<ResponseModel<T>>`. Explain the `ResponseModel<T>` envelope
  convention used across the API.
- Model binding: `[FromQuery] string model` then `JsonConvert.DeserializeObject<ServerModels>(model)` —
  explain why they pass a JSON blob as a query string param, the trade-offs, and the more idiomatic
  `[FromBody]`/typed-binding alternative.
- Routing: attribute routing, route templates, the `[controller]` token.
- Dependency Injection from the consumer side: constructor injection in controllers, and a thorough
  treatment of AddSingleton/AddScoped/AddTransient using the REAL registrations in
  ServiceCollectionExtension.cs and Program.cs. Explain `AddHttpClient<IJobServiceClient, JobServiceClient>`
  and the captive-dependency trap (scoped DbContext into singleton).
- Note the large block of commented-out `AddHostedService<...>` registrations — explain what hosted
  services are (forward-ref Part 07) and that they're currently disabled.
- Swagger/OpenAPI: AddEndpointsApiExplorer + AddSwaggerGen + UseSwagger/UseSwaggerUI.
- AutoMapper & JSON options registration (AddAutoMapper, AddJsonOptions + UtcDateTimeConverter) —
  brief, forward-ref Part 06.

Follow the SHARED STYLE CONTRACT. Pitfalls section must cover: disabled exception middleware,
JSON-blob-in-query-string binding, and DI lifetime mistakes.
```

---

## PROMPT — Part 05: EF Core & Data Access (`05-ef-core-data-access.md`)

```
Write docs/learning/05-ef-core-data-access.md — "Part 05 — Entity Framework Core & Data Access".

READ FIRST:
- CashTrax.Recon.Infrastructure/Data/CashTraxContext.cs  AND  CashTraxContextPartial.cs
- CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs   (the generic repo — central exhibit)
- CashTrax.Recon.Core/IRepositories/Base/IRepository.cs
- CashTrax.Recon.Core/Entities/BaseEntity.cs  + 3-4 concrete entities (Activity.cs, AdjustmentLedger.cs,
  Balance.cs, plus one with navigation properties)
- One concrete repository, e.g. CashTrax.Recon.Infrastructure/Repositories/BreaksRepository.cs

COVER:
- ORM concept: object<->relational mapping, why it exists.
- DbContext as Unit of Work; DbSet<T> as a table (show the many `DbSet` props in CashTraxContext);
  `Set<T>()` generic access used in Repository.cs.
- Entities & mapping: how properties map to columns, the BaseEntity audit columns, primary keys
  (note Repository.cs assumes a key property literally named "ID"/"Id" — discuss the fragility),
  navigation properties and `Include` (eager loading) in `GetQueryableList`.
- Change tracking: tracked vs `AsNoTracking()` (used in GetAllAsync/GetQueryableList) — explain WHY
  read-only queries use AsNoTracking (perf, no accidental updates). Explain EntityState, Detached, and
  the manual detach dance in UpdateAsync, plus `ChangeTracker.Clear()` in UpdateRangeAsyncs.
- SaveChanges / SaveChangesAsync and the implicit transaction per SaveChanges.
- IQueryable vs IEnumerable: the BIG one. `GetQueryableList(Func<T,bool> condition, ...)` takes a
  **Func**, and applying `.Where(condition)` on a Func forces CLIENT-SIDE evaluation (loads rows then
  filters in memory). Show why this is a performance/correctness problem at scale and the fix
  (`Expression<Func<T,bool>>` so it translates to SQL). Cross-ref Part 03.
- CRUD via the repo: AddAsync/AddRangeAsync, UpdateAsync/UpdateRange, DeleteAsync, the clever
  `DeleteByIdsAsync<T>` stub-entity bulk delete (explain Activator.CreateInstance + reflection +
  RemoveRange — what it does and its assumptions).
- Repository pattern (full): why wrap EF at all, interface in Core / impl in Infrastructure, pros/cons
  (some argue DbContext is already a repo+UoW). Cross-ref Part 06.
- Migrations & scaffolding: mention Microsoft.EntityFrameworkCore.Tools, that this context looks
  DB-first/scaffolded (partial class + virtual DbSets), `dotnet ef` basics.
- Pitfalls: the `throw ex;` stack-trace reset (recap), the "ID" reflection assumption, client-side
  evaluation, N+1 queries, and tracking pitfalls.

Follow the SHARED STYLE CONTRACT. Check-yourself must include IQueryable-vs-IEnumerable and AsNoTracking.
```

---

## PROMPT — Part 06: Architecture & Design Patterns (`06-architecture-and-patterns.md`)

```
Write docs/learning/06-architecture-and-patterns.md — "Part 06 — Architecture & Design Patterns:
Layered/Clean Architecture, SOLID, DTOs, AutoMapper".

READ FIRST:
- The folder layout of all 5 projects (Core, Infrastructure, Services, Api, FileInterface.Infrastructure)
- CashTrax.Recon.Api/ServiceCollectionExtension.cs   (the interface→impl wiring = the seams)
- CashTrax.Recon.Core/IRepositories/* and CashTrax.Recon.Services/Interface/*
- A representative service, e.g. CashTrax.Recon.Services/BreaksService.cs (READ IT) and its repo
- CashTrax.Recon.Services/Mapper/* and CashTrax.Recon.Core/DTOs/* (AutoMapper + DTO shapes)
- CashTrax.Recon.Core/Entities/BaseEntity.cs

COVER:
- The layered/Clean Architecture in THIS repo: draw the dependency diagram (Api→Services→Infrastructure→Core,
  all →Core, Core→nothing). Explain why interfaces live in Core but implementations in Infrastructure
  (Dependency Inversion). Map each project to a Clean-Architecture ring.
- SOLID, each principle with a concrete example from this codebase:
  S — controllers thin, services hold logic, repos hold data access.
  O — adding a new entity = new repo/service without changing the base Repository<T>.
  L — Repository<T> substitutable for IRepository<T>.
  I — many small interfaces (IBreaksService, IPublisher, IReconNotificationHubService) vs one fat one.
  D — high-level Services depend on Core abstractions, not Infrastructure concretes.
- Patterns present: Repository, Unit of Work (DbContext), Dependency Injection, DTO, Mapper/Adapter,
  Publisher (pub/sub), Extension methods as composition (RegisterServices), Options pattern (if present),
  Hosted/Background Service (forward Part 07), Middleware (chain of responsibility).
- DTOs vs Entities: WHY separate them (don't leak DB shape to clients, versioning, security, shaping).
  Show a DTO (e.g. BreakTransactionDTO) vs its entity, and the `ResponseModel<T>` envelope.
- AutoMapper: the AddAutoMapper call in Program.cs (with the ShouldMapProperty config) and a mapping
  profile from the Mapper folder; pros/cons vs manual mapping.
- Where this repo deviates from clean theory (be honest): controllers doing JSON (de)serialization,
  ICtinCallbackService implemented in Infrastructure but named like a service, some interfaces named
  I...Service living under Core/IRepositories, big commented-out sections. Teach judgment, not dogma.

Follow the SHARED STYLE CONTRACT.
```

---

## PROMPT — Part 07: Messaging, Real-time & Background Processing (`07-messaging-realtime-background.md`)

```
Write docs/learning/07-messaging-realtime-background.md — "Part 07 — Messaging, Real-time & Background
Processing: Azure Service Bus, SignalR, Hosted Services, Channels".

READ FIRST:
- CashTrax.Recon.Services/MQPubSub/Publisher.cs  + IPublisher (Services/Interface)
- CashTrax.Recon.Services/MQPubSub/  (ReconManagerService.cs, ReconWorkflowManager.cs,
  WebSocketManager.cs, WebSocketRequestTaskService.cs, JobServiceClient.cs, ReconJob.cs)
- CashTrax.Recon.Services/MQPubSub/ActionServices/   (the hosted-service action handlers)
- CashTrax.Recon.Services/Hubs/NotificationHub.cs, ReconNotificationHubService.cs,
  IReconNotificationHubService.cs
- CashTrax.Recon.Api/Program.cs   (AddSignalR, ServiceBusClient singleton + retry options, MapHub("/client"))
- CashTrax.Recon.Api/ServiceCollectionExtension.cs   (Channel.CreateUnbounded<...>, the commented
  AddHostedService<...> registrations)

COVER:
- WHY async messaging: decoupling, load leveling, resilience, long-running reconciliation jobs that must
  not block HTTP requests. Synchronous-vs-asynchronous communication.
- Azure Service Bus: queues vs topics, the ServiceBusClient registered as a SINGLETON with exponential
  retry (explain the RetryOptions in Program.cs), the Publisher pattern (serialize→bytes→ServiceBusMessage
  with a Guid MessageId for idempotency), CreateSender + SendMessageAsync. Explain consumers/processors
  conceptually and where ActionServices fit.
- Hosted services / BackgroundService (IHostedService): what they are, lifecycle (StartAsync/ExecuteAsync/
  StopAsync), and that MANY are currently COMMENTED OUT in ServiceCollectionExtension.cs — explain what
  each would do (AIMatchActionService, StartActionService, ReconManagerService, RollbackService,
  ReconStatusUpdateService, etc.) and the architectural intent (a queue-driven worker pipeline).
- System.Threading.Channels: `Channel.CreateUnbounded<WebSocketRequestType>()` etc. registered as
  singletons — the in-process producer/consumer pattern, bounded vs unbounded, backpressure; contrast
  with Service Bus (in-proc vs durable cross-process).
- SignalR (real-time): the self-hosted hub at /client (NOT Azure SignalR despite the package), groups by
  userId, OnConnectedAsync/OnDisconnectedAsync, server→client `Clients.User(...).SendAsync("ReceiveMessage")`
  and `Clients.Group(...)`, the JWT-over-query-string `access_token` handshake for WebSockets (cross-ref
  Part 08), and IReconNotificationHubService as the app-facing wrapper.
- The end-to-end async workflow: HTTP request → publish job to Service Bus → worker processes →
  SignalR pushes progress/result back to the user's browser. Draw it.

Follow the SHARED STYLE CONTRACT. Pitfalls: sync-over-async in Publisher (recap Part 03), commented-out
workers meaning jobs may not be consumed, SignalR scale-out needing a backplane (forward Part 09),
WebSocket auth quirk.
```

---

## PROMPT — Part 08: Security, Configuration & Cross-cutting (`08-security-config-crosscutting.md`)

```
Write docs/learning/08-security-config-crosscutting.md — "Part 08 — Security, Configuration &
Cross-cutting Concerns: Auth, Key Vault, CORS, Logging, Error Handling".

READ FIRST:
- CashTrax.Recon.Api/Program.cs   (the auth block, KeyVault bootstrap, CORS, Serilog, the DevAuthHandler)
- CashTrax.Recon.Api/Middleware/ExceptionHandlingMiddleware.cs
- CashTrax.Recon.Core/SecretService.cs and Core/Helpers/AzureHelper.cs (READ them)
- A controller showing [Authorize], e.g. BreaksController.cs; NotificationHub.cs ([Authorize] on hub)

COVER:
- AuthN vs AuthZ. JWT bearer tokens: structure (header/payload/signature), how AddJwtBearer validates
  Issuer/Audience/Lifetime against Authority, claims (sub/scp/tfp), and the custom OnTokenValidated checks
  (must contain scope user_impersonation and B2C policy B2C_1_cashtrax_susi). Azure AD B2C context.
- The Development vs Production auth split: the DevAuthHandler that fabricates a synthetic identity with no
  token for localhost — explain it's a productivity tool and the DANGER if it ever ran in prod (gated by
  IsDevelopment()). NameClaimType="sub".
- WebSocket auth nuance: WebSockets can't send Authorization headers, so SignalR passes the JWT as
  ?access_token=...; the OnMessageReceived event reads it for paths under /client. Cross-ref Part 07.
- [Authorize] attribute on controllers and the hub; authorization vs anonymous endpoints.
- Secrets management: Key Vault bootstrap (recap Part 02) — ClientSecretCredential, pulling all secrets at
  startup into SecretService, AzureHelper.Initialize. DISCUSS the bootstrapping paradox (the KV client
  secret itself sits in plain configuration) and better options (Managed Identity / DefaultAzureCredential —
  note the commented-out line in Program.cs).
- CORS: the cashtraxuiOrigins policy, WithOrigins + AllowCredentials (required for SignalR), why
  AllowCredentials forbids the AllowAnyOrigin wildcard, and that CORS must run before auth/mapping.
- Logging & observability: Serilog config (ReadFrom.Configuration, EF level override to Error,
  Enrich.FromLogContext, Console + AzureBlobStorage sinks with daily file naming), structured logging with
  message templates (show the {ConnectionId}/{UserId} templates in NotificationHub), correlation, and that
  log4net is ALSO referenced (legacy) — dual logging stacks.
- Centralized error handling: the ExceptionMiddleware (maps exceptions→status codes, returns {Code,Message}
  with CT-500/CT-403, hides internals) and the fact it's currently COMMENTED OUT in Program.cs — security/UX
  consequence. Tie back to the `throw ex;` anti-pattern (Part 01/05).
- Brief: HTTPS redirection, security headers, input validation, the risk of deserializing arbitrary JSON
  from query strings (Part 04).

Follow the SHARED STYLE CONTRACT.
```

---

## PROMPT — Part 09: System Design Concepts (`09-system-design.md`)

```
Write docs/learning/09-system-design.md — "Part 09 — System Design Concepts (taught through OCM_RECON)".

READ FIRST (skim to ground claims, don't quote heavily):
- Program.cs (host, DI, Service Bus retry, SignalR, Key Vault, Linux containers, CORS)
- ServiceCollectionExtension.cs (lifetimes, channels, hosted services)
- Publisher.cs / NotificationHub.cs / Repository.cs
- azure-pipelines.yml + azure-pipelines-1.yml at repo root (CI/CD)

This part teaches transferable SYSTEM DESIGN principles, using THIS system as the worked example.
COVER (each: define the concept, then show how OCM_RECON does/should embody it):
- Architecture styles: layered monolith vs microservices vs modular monolith — classify this app
  (a layered monolith API + queue workers + separate Job service via JobServiceClient/HttpClient).
- Statelessness & horizontal scaling: why the API should be stateless (auth in JWT, no session) so you can
  run N instances behind a load balancer; what breaks scale-out: in-memory SecretService cache (fine,
  rebuilt per instance), in-process Channels (NOT shared across instances), and SignalR groups — which need
  a Redis/Azure SignalR BACKPLANE to work across instances (call out that the app self-hosts SignalR).
- Asynchronous processing & queues: Service Bus as load-leveling/buffering; decoupling producers/consumers;
  worker pipeline (the hosted-service action chain); retry/backoff (the exponential RetryOptions);
  dead-letter queues; competing consumers.
- Idempotency & exactly-once vs at-least-once delivery: the Guid MessageId in Publisher; why consumers must
  be idempotent because Service Bus is at-least-once; reconciliation must not double-apply.
- Data & consistency: SQL Server as system of record; transactions per SaveChanges; eventual consistency
  between the async pipeline and the read API; the CAP theorem framed for this app; snapshots as
  point-in-time consistency.
- Performance: AsNoTracking for reads, the IQueryable client-eval pitfall at scale (Part 05), N+1, caching
  (AddMemoryCache — per-instance cache, invalidation challenges), connection pooling (HttpClientFactory),
  pagination for break lists.
- Resilience & reliability: retries, timeouts, circuit breakers (conceptual), graceful degradation, the
  KeepAlive/ClientTimeout SignalR settings, health checks (note if absent — recommend adding).
- Security at design level: defense in depth, least privilege (Managed Identity over client secret),
  secret rotation, transport security. Cross-ref Part 08.
- Observability: logs (Serilog→Blob), the need for metrics + distributed tracing + correlation IDs across
  the API→queue→worker→SignalR hops; recommend OpenTelemetry.
- Deployment: Linux containers, CI/CD pipelines (the azure-pipelines files), environments (Dev/UAT/Prod),
  config/secrets per environment, blue-green/rolling deploys (conceptual).
- A scaling narrative: "what happens as reconciliation volume 10x's" — bottlenecks and the order you'd fix
  them (DB indexing/queries → worker scale-out → SignalR backplane → read replicas/caching → partitioning).

Follow the SHARED STYLE CONTRACT, but code snippets are optional here; favor diagrams (ASCII) and
trade-off tables. Be honest about gaps in the current design and frame them as "what you'd improve."
```

---

## PROMPT — Part 10: End-to-End Walkthroughs & Glossary (`10-end-to-end-walkthroughs.md`)

```
Write docs/learning/10-end-to-end-walkthroughs.md — "Part 10 — Putting It All Together: End-to-End
Walkthroughs & Glossary".

READ FIRST: enough of the relevant controllers/services/repos/hub/publisher to trace two real flows
accurately. Suggested:
- Flow A (synchronous read): GET /api/Breaks/GetCashBreaks
  Trace: Kestrel → middleware (routing/CORS/auth/authz) → BreaksController.GetCashBreaks →
  JsonConvert deserialize ServerModels → IBreaksService.GetBreaksList(models, "Cash") → BreaksService →
  IBreaksRepository → CashTraxContext/EF Core → SQL → entities → DTO mapping (AutoMapper) →
  ResponseModel<BreakTransactionDTO> → JSON (UtcDateTimeConverter) → response. Show each file/line.
- Flow B (asynchronous job + real-time): a recon/turbo-match style request that publishes to Service Bus
  → (would-be) hosted-service worker consumes → updates DB → ReconNotificationHubService →
  NotificationHub → SignalR pushes "ReceiveMessage" to the user's browser group. Be explicit that some
  worker registrations are currently commented out, and describe the intended full path.

ALSO INCLUDE:
- A numbered "if you change X, what files do you touch" guide (e.g. add a new endpoint; add a new entity +
  repo + service + DI registration; add a new queue message type; add a new SignalR message).
- A consolidated GLOSSARY (merge/expand the one in Part 00): assembly, entity, DTO, repository, service,
  DI, lifetime, middleware, hub, queue/topic, break, match, ledger, snapshot, idempotency, backplane,
  AsNoTracking, IQueryable, claim, scope, etc.
- A one-page "cheat sheet" mapping every major concept to its file (expand the Part 00 table).
- A "where to go next" reading list (official .NET/EF/ASP.NET/Azure docs).

Follow the SHARED STYLE CONTRACT. This is the capstone — it should make a newcomer able to navigate and
extend the codebase confidently.
```

---

## Optional add-on prompts (if you want even deeper coverage later)

- **Testing (`11-testing.md`)** — read the `_ftest` project; teach unit vs integration tests, mocking
  interfaces (the whole point of the `I...` abstractions), `WebApplicationFactory`, test data, and how the
  DI/interface design makes the code testable. Note current test coverage honestly.
- **File ingestion (`12-file-interface.md`)** — read `CashTrax.FileInterface.Infrastructure` and the
  `SSH.NET`/SFTP usage; teach file ingestion pipelines, parsing, and how imported data enters reconciliation.
- **The reconciliation domain (`13-domain-deep-dive.md`)** — read CustomRecon, AI Match Utils, TurboMatch;
  teach the matching/break/grouping/adjustment domain model in depth.

---

### Progress tracker

After generating each part, flip its row to ✅ in [00-LEARNING-PATH.md](00-LEARNING-PATH.md) §0 table.

| Part | File | Done? |
|------|------|-------|
| 03 | 03-csharp-advanced.md | ✅ |
| 04 | 04-aspnet-core-web-api.md | ✅ |
| 05 | 05-ef-core-data-access.md | ✅ |
| 06 | 06-architecture-and-patterns.md | ✅ |
| 07 | 07-messaging-realtime-background.md | ✅ |
| 08 | 08-security-config-crosscutting.md | ✅ |
| 09 | 09-system-design.md | ✅ |
| 10 | 10-end-to-end-walkthroughs.md | ✅ |