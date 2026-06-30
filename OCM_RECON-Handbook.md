#  Developer Learning Handbook

*Learning C#, .NET & System Design through the  codebase*

> Generated 2026-06-26 · 11 part(s) included.
> This handbook is assembled automatically from the part files in `docs/learning/`. As more parts (03–10) are written, re-run `build_handbook.py` to refresh it.

---

## Table of Contents

- **[Complete Learning Path](#part-00)**
  - [0. How to use this curriculum](#p00-0-how-to-use-this-curriculum)
  - [1. What is this project? (the 60-second mental model)](#p00-1-what-is-this-project-the-60-second-mental-model)
  - [2. The solution at a glance (the layers)](#p00-2-the-solution-at-a-glance-the-layers)
  - [3. The technology map (and which part teaches it)](#p00-3-the-technology-map-and-which-part-teaches-it)
  - [4. Glossary of the most important terms (quick reference)](#p00-4-glossary-of-the-most-important-terms-quick-reference)
  - [5. Prerequisites & setup](#p00-5-prerequisites-setup)
- **[Part 01 — C# Language Fundamentals](#part-01)**
  - [1.1 What C# is, and how it runs](#p01-1-1-what-c-is-and-how-it-runs)
  - [1.2 Types: value types vs. reference types](#p01-1-2-types-value-types-vs-reference-types)
  - [1.3 Variables, declarations, and `var`](#p01-1-3-variables-declarations-and-var)
  - [1.4 Operators, control flow, and expressions](#p01-1-4-operators-control-flow-and-expressions)
  - [1.5 Methods (functions)](#p01-1-5-methods-functions)
  - [1.6 Classes, objects, and members](#p01-1-6-classes-objects-and-members)
  - [1.7 Properties (the most common member in the model)](#p01-1-7-properties-the-most-common-member-in-the-model)
  - [1.8 Inheritance, `base`, and `override`](#p01-1-8-inheritance-base-and-override)
  - [1.9 Interfaces (the backbone of this codebase)](#p01-1-9-interfaces-the-backbone-of-this-codebase)
  - [1.10 A first look at `async`/`await` (deepened in Part 03)](#p01-1-10-a-first-look-at-async-await-deepened-in-part-03)
  - [1.11 Collections you'll see everywhere](#p01-1-11-collections-you-ll-see-everywhere)
  - [1.12 Exceptions and error handling](#p01-1-12-exceptions-and-error-handling)
  - [1.13 Enums](#p01-1-13-enums)
  - [1.14 Static members and classes](#p01-1-14-static-members-and-classes)
  - [1.15 Comments, regions, and XML docs](#p01-1-15-comments-regions-and-xml-docs)
  - [1.16 Putting the language together: read this real method](#p01-1-16-putting-the-language-together-read-this-real-method)
  - [1.17 Check yourself](#p01-1-17-check-yourself)
- **[Part 02 — .NET Platform, Runtime & Project System](#part-02)**
  - [2.1 What ".NET" actually is](#p02-2-1-what-net-actually-is)
  - [2.2 The target framework: `net10.0`](#p02-2-2-the-target-framework-net10-0)
  - [2.3 Projects, assemblies, and references](#p02-2-3-projects-assemblies-and-references)
  - [2.4 NuGet packages (third-party dependencies)](#p02-2-4-nuget-packages-third-party-dependencies)
  - [2.5 The build & run pipeline](#p02-2-5-the-build-run-pipeline)
  - [2.6 The application entry point and the Generic Host](#p02-2-6-the-application-entry-point-and-the-generic-host)
  - [2.7 Configuration & secrets (where settings come from)](#p02-2-7-configuration-secrets-where-settings-come-from)
  - [2.8 The Dependency Injection container (the platform's spine)](#p02-2-8-the-dependency-injection-container-the-platform-s-spine)
  - [2.9 How a request flows through the platform (preview)](#p02-2-9-how-a-request-flows-through-the-platform-preview)
  - [2.10 Check yourself](#p02-2-10-check-yourself)
- **[Part 03 — Advanced C#: Generics, LINQ, async/await, Delegates, Nullable](#part-03)**
  - [3.1 Generics: write the code once, use it for every type](#p03-3-1-generics-write-the-code-once-use-it-for-every-type)
  - [3.2 Delegates and lambdas — and the `Func` vs `Expression<Func>` trap](#p03-3-2-delegates-and-lambdas-and-the-func-vs-expression-trap)
  - [3.3 Events: delegates with a subscription model (brief)](#p03-3-3-events-delegates-with-a-subscription-model-brief)
  - [3.4 LINQ: one query language for collections *and* databases](#p03-3-4-linq-one-query-language-for-collections-and-databases)
  - [3.5 `async`/`await`, deeply](#p03-3-5-async-await-deeply)
  - [3.6 Nullable reference types (because `<Nullable>enable</Nullable>`)](#p03-3-6-nullable-reference-types-because-enable)
  - [3.7 Other modern C# you'll meet in this repo](#p03-3-7-other-modern-c-you-ll-meet-in-this-repo)
  - [3.8 Common pitfalls (consolidated)](#p03-3-8-common-pitfalls-consolidated)
  - [3.9 Check yourself](#p03-3-9-check-yourself)
- **[Part 04 — ASP.NET Core Web API: Hosting, Middleware, Controllers, Routing, DI](#part-04)**
  - [4.1 The 30-second mental model](#p04-4-1-the-30-second-mental-model)
  - [4.2 Hosting recap and the request lifecycle](#p04-4-2-hosting-recap-and-the-request-lifecycle)
  - [4.3 What middleware actually is](#p04-4-3-what-middleware-actually-is)
  - [4.4 Why pipeline order matters](#p04-4-4-why-pipeline-order-matters)
  - [4.5 The disabled exception middleware (a real gap in this codebase)](#p04-4-5-the-disabled-exception-middleware-a-real-gap-in-this-codebase)
  - [4.6 Controllers and actions](#p04-4-6-controllers-and-actions)
  - [4.7 The `ResponseModel<T>` envelope convention](#p04-4-7-the-responsemodel-envelope-convention)
  - [4.8 Routing: attribute routing and templates](#p04-4-8-routing-attribute-routing-and-templates)
  - [4.9 Model binding (and the JSON-blob-in-a-query-string pattern)](#p04-4-9-model-binding-and-the-json-blob-in-a-query-string-pattern)
  - [4.10 Dependency Injection from the consumer side](#p04-4-10-dependency-injection-from-the-consumer-side)
  - [4.11 Typed `HttpClient` and the captive-dependency trap](#p04-4-11-typed-httpclient-and-the-captive-dependency-trap)
  - [4.12 The disabled hosted services (background work)](#p04-4-12-the-disabled-hosted-services-background-work)
  - [4.13 Swagger, JSON options, and AutoMapper (the rest of Phase A)](#p04-4-13-swagger-json-options-and-automapper-the-rest-of-phase-a)
  - [4.14 Common pitfalls (several live in this codebase)](#p04-4-14-common-pitfalls-several-live-in-this-codebase)
  - [4.15 Check yourself](#p04-4-15-check-yourself)
- **[Part 05 — Entity Framework Core & Data Access](#part-05)**
  - [5.1 What an ORM is, and why it exists](#p05-5-1-what-an-orm-is-and-why-it-exists)
  - [5.2 The `DbContext`: your session with the database](#p05-5-2-the-dbcontext-your-session-with-the-database)
  - [5.3 Entities & mapping: from C# property to SQL column](#p05-5-3-entities-mapping-from-c-property-to-sql-column)
  - [5.4 Change tracking (the heart of EF Core)](#p05-5-4-change-tracking-the-heart-of-ef-core)
  - [5.5 `SaveChanges` and the implicit transaction](#p05-5-5-savechanges-and-the-implicit-transaction)
  - [5.6 `IQueryable<T>` vs `IEnumerable<T>` — the most important idea in this part](#p05-5-6-iqueryable-vs-ienumerable-the-most-important-idea-in-this-part)
  - [5.7 CRUD through the generic repository](#p05-5-7-crud-through-the-generic-repository)
  - [5.8 Raw SQL & stored procedures (`FromSqlRaw`)](#p05-5-8-raw-sql-stored-procedures-fromsqlraw)
  - [5.9 The Repository pattern (and whether it's worth it)](#p05-5-9-the-repository-pattern-and-whether-it-s-worth-it)
  - [5.10 Migrations & scaffolding (where the model came from)](#p05-5-10-migrations-scaffolding-where-the-model-came-from)
  - [5.11 Common pitfalls (several live in this repo)](#p05-5-11-common-pitfalls-several-live-in-this-repo)
  - [5.12 Check yourself](#p05-5-12-check-yourself)
- **[Part 06 — Architecture & Design Patterns](#part-06)**
  - [06.1 The problem architecture solves](#p06-06-1-the-problem-architecture-solves)
  - [06.2 The four projects and the dependency rule](#p06-06-2-the-four-projects-and-the-dependency-rule)
  - [06.3 Mapping the projects to Clean-Architecture rings](#p06-06-3-mapping-the-projects-to-clean-architecture-rings)
  - [06.4 Why interfaces live in Core but implementations in Infrastructure](#p06-06-4-why-interfaces-live-in-core-but-implementations-in-infrastructure)
  - [06.5 SOLID, grounded in this code](#p06-06-5-solid-grounded-in-this-code)
  - [06.6 The design patterns present in this repo](#p06-06-6-the-design-patterns-present-in-this-repo)
  - [06.7 DTOs vs Entities — why two shapes for "the same thing"](#p06-06-7-dtos-vs-entities-why-two-shapes-for-the-same-thing)
  - [06.8 AutoMapper — entity ⇄ DTO without hand-written copy code](#p06-06-8-automapper-entity-dto-without-hand-written-copy-code)
  - [06.9 Where this repo deviates from clean theory (be honest)](#p06-06-9-where-this-repo-deviates-from-clean-theory-be-honest)
  - [06.10 Common pitfalls](#p06-06-10-common-pitfalls)
  - [06.11 Check yourself](#p06-06-11-check-yourself)
- **[Part 07 — Messaging, Real-time & Background Processing](#part-07)**
  - [07.1 The problem: why you can't do everything in the request](#p07-07-1-the-problem-why-you-can-t-do-everything-in-the-request)
  - [07.2 Synchronous vs asynchronous communication](#p07-07-2-synchronous-vs-asynchronous-communication)
  - [07.3 The moving parts, at a glance](#p07-07-3-the-moving-parts-at-a-glance)
  - [07.4 Azure Service Bus: queues vs topics](#p07-07-4-azure-service-bus-queues-vs-topics)
  - [07.5 The `ServiceBusClient` — one singleton, with retry](#p07-07-5-the-servicebusclient-one-singleton-with-retry)
  - [07.6 The producer: `IPublisher` / `Publisher`](#p07-07-6-the-producer-ipublisher-publisher)
  - [07.7 The consumer: `ServiceBusProcessor` inside a `BackgroundService`](#p07-07-7-the-consumer-servicebusprocessor-inside-a-backgroundservice)
  - [07.8 Hosted services & `BackgroundService` — and the pipeline that's switched off](#p07-07-8-hosted-services-backgroundservice-and-the-pipeline-that-s-switched-off)
  - [07.9 `System.Threading.Channels` — the in-process pipeline](#p07-07-9-system-threading-channels-the-in-process-pipeline)
  - [07.10 The in-process orchestrator: `ReconWorkflowManager`](#p07-07-10-the-in-process-orchestrator-reconworkflowmanager)
  - [07.11 SignalR — pushing results back to the browser](#p07-07-11-signalr-pushing-results-back-to-the-browser)
  - [07.12 The WebSocket auth handshake (`access_token` query string)](#p07-07-12-the-websocket-auth-handshake-accesstoken-query-string)
  - [07.13 Two real-time stacks (a migration in progress)](#p07-07-13-two-real-time-stacks-a-migration-in-progress)
  - [07.14 The end-to-end async workflow (intended)](#p07-07-14-the-end-to-end-async-workflow-intended)
  - [07.15 Common pitfalls](#p07-07-15-common-pitfalls)
  - [07.16 Check yourself](#p07-07-16-check-yourself)
- **[Part 08 — Security, Configuration & Cross-cutting Concerns](#part-08)**
  - [08.1 What "cross-cutting" means](#p08-08-1-what-cross-cutting-means)
  - [08.2 Authentication vs Authorization — the two questions](#p08-08-2-authentication-vs-authorization-the-two-questions)
  - [08.3 JWT bearer tokens — what's actually in the token](#p08-08-3-jwt-bearer-tokens-what-s-actually-in-the-token)
  - [08.4 `AddJwtBearer` — the standard validations](#p08-08-4-addjwtbearer-the-standard-validations)
  - [08.5 The B2C custom checks: `OnTokenValidated`](#p08-08-5-the-b2c-custom-checks-ontokenvalidated)
  - [08.6 The Dev vs Prod auth split — and the loaded gun](#p08-08-6-the-dev-vs-prod-auth-split-and-the-loaded-gun)
  - [08.7 Secrets management: the Key Vault bootstrap (and its paradox)](#p08-08-7-secrets-management-the-key-vault-bootstrap-and-its-paradox)
  - [08.8 CORS — which browsers may call the API](#p08-08-8-cors-which-browsers-may-call-the-api)
  - [08.9 The pipeline order, security-first](#p08-08-9-the-pipeline-order-security-first)
  - [08.10 `[Authorize]` on controllers and the hub](#p08-08-10-authorize-on-controllers-and-the-hub)
  - [08.11 Logging & observability — Serilog → Console + Blob](#p08-08-11-logging-observability-serilog-console-blob)
  - [08.12 Centralized error handling — the middleware that's switched off](#p08-08-12-centralized-error-handling-the-middleware-that-s-switched-off)
  - [08.13 Other cross-cutting hardening (brief)](#p08-08-13-other-cross-cutting-hardening-brief)
  - [08.14 Common pitfalls](#p08-08-14-common-pitfalls)
  - [08.15 Check yourself](#p08-08-15-check-yourself)
- **[Part 09 — System Design Concepts (taught through OCM_RECON)](#part-09)**
  - [09.1 How to read this part](#p09-09-1-how-to-read-this-part)
  - [09.2 Architecture style: what *kind* of system is this?](#p09-09-2-architecture-style-what-kind-of-system-is-this)
  - [09.3 Statelessness & horizontal scaling](#p09-09-3-statelessness-horizontal-scaling)
  - [09.4 Asynchronous processing & queues (load leveling)](#p09-09-4-asynchronous-processing-queues-load-leveling)
  - [09.5 Delivery guarantees & idempotency](#p09-09-5-delivery-guarantees-idempotency)
  - [09.6 Data & consistency](#p09-09-6-data-consistency)
  - [09.7 Performance & efficiency](#p09-09-7-performance-efficiency)
  - [09.8 Resilience & reliability](#p09-09-8-resilience-reliability)
  - [09.9 Security at the design level](#p09-09-9-security-at-the-design-level)
  - [09.10 Observability](#p09-09-10-observability)
  - [09.11 Deployment](#p09-09-11-deployment)
  - [09.12 A scaling narrative: "what if recon volume 10×'s?"](#p09-09-12-a-scaling-narrative-what-if-recon-volume-10-s)
  - [09.13 Common pitfalls (design level)](#p09-09-13-common-pitfalls-design-level)
  - [09.14 Check yourself](#p09-09-14-check-yourself)
- **[Part 10 — Putting It All Together: End-to-End Walkthroughs & Glossary](#part-10)**
  - [10.1 How to read a flow](#p10-10-1-how-to-read-a-flow)
  - [10.2 Flow A — synchronous read: `GET /api/Breaks/GetCashBreaks`](#p10-10-2-flow-a-synchronous-read-get-api-breaks-getcashbreaks)
  - [10.3 Flow B — asynchronous workflow: run a reconciliation](#p10-10-3-flow-b-asynchronous-workflow-run-a-reconciliation)
  - [10.4 The `ResponseModel<T>` envelope](#p10-10-4-the-responsemodel-envelope)
  - [10.5 "If you change X, what files do you touch?"](#p10-10-5-if-you-change-x-what-files-do-you-touch)
  - [10.6 Consolidated glossary](#p10-10-6-consolidated-glossary)
  - [10.7 Cheat sheet — concept → file](#p10-10-7-cheat-sheet-concept-file)
  - [10.8 The recurring "smells" — one place to remember them](#p10-10-8-the-recurring-smells-one-place-to-remember-them)
  - [10.9 Where to go next (official docs)](#p10-10-9-where-to-go-next-official-docs)
  - [10.10 Check yourself](#p10-10-10-check-yourself)

---

<a id="part-00"></a>

# OCM_RECON — Complete Learning Path

> A from-scratch teaching curriculum for **C#**, **.NET**, and **system design**, taught
> *through the real code of this project* (`CashTrax.Recon`). Every concept is explained from
> first principles and then pointed at the exact file in this repo where it actually lives, so
> you learn the idea and immediately see it working in production code.

---

<a id="p00-0-how-to-use-this-curriculum"></a>

## 0. How to use this curriculum

This is a **multi-part course**. A single document cannot teach everything well, so the material is
split into focused parts. Each part is a standalone document that:

1. Explains the concept **from zero** (assume no prior knowledge).
2. Shows the **minimal correct example**.
3. Shows **where it appears in THIS project**, with a clickable file link.
4. Lists **common pitfalls** (including a few that exist in this very codebase).
5. Ends with **"Check yourself"** questions.

**Read in order.** Parts 1–3 are the language and runtime. Parts 4–8 are how this project is
actually built. Part 9 is system design. Part 10 ties everything together with end-to-end
walkthroughs.

| Part | File | Topic | Status |
|------|------|-------|--------|
| 00 | [00-LEARNING-PATH.md](#part-00) | This index + concept→code map | ✅ Written |
| 01 | [01-csharp-fundamentals.md](#part-01) | C# language fundamentals | ✅ Written |
| 02 | [02-dotnet-platform.md](#part-02) | .NET platform, runtime, project system | ✅ Written |
| 03 | [03-csharp-advanced.md](#part-03) | Generics, LINQ, async/await, delegates, nullable | ✅ Written |
| 04 | [04-aspnet-core-web-api.md](#part-04) | Hosting, middleware, controllers, routing, DI | ✅ Written |
| 05 | [05-ef-core-data-access.md](#part-05) | EF Core, DbContext, repository pattern, tracking | ✅ Written |
| 06 | [06-architecture-and-patterns.md](#part-06) | Layered/Clean architecture, SOLID, DTO/Mapper | ✅ Written |
| 07 | [07-messaging-realtime-background.md](#part-07) | Service Bus pub/sub, SignalR, hosted services, channels | ✅ Written |
| 08 | [08-security-config-crosscutting.md](#part-08) | JWT/B2C, Key Vault, CORS, logging, error handling | ✅ Written |
| 09 | [09-system-design.md](#part-09) | Scalability, statelessness, queues, consistency, observability | ✅ Written |
| 10 | [10-end-to-end-walkthroughs.md](#part-10) | Full request + workflow traces, glossary | ✅ Written |

> The prompts to generate parts 03–10 are in [`PROMPTS-FOR-OTHER-AGENTS.md`](PROMPTS-FOR-OTHER-AGENTS.md).
> Hand each prompt to an agent (or do them yourself one at a time). Mark the status ✅ as each is done.

---

<a id="p00-1-what-is-this-project-the-60-second-mental-model"></a>

## 1. What is this project? (the 60-second mental model)

 "Reconciliation" means: take two (or more)
sets of financial records that *should* agree — for example, what *our* ledger says we hold in cash vs.
what the *bank/custodian* statement says — and automatically match the entries. Anything that does **not**
match is called a **break**, and humans (or AI) investigate and resolve breaks.

In plain software terms, the system:

- Ingests financial transaction data,
- Runs **matching rules** (and an **AI match** step) to pair up records,
- Surfaces unmatched records as **breaks** for review,
- Lets users **group, adjust, and resolve** those breaks,
- Pushes **real-time updates** to the UI while long jobs run,
- Produces **reports, exports, and snapshots**.

You don't need to understand reconciliation finance to learn the tech. Treat "break", "match", "ledger",
"snapshot" as domain nouns — the *engineering* is what this course teaches.

---

<a id="p00-2-the-solution-at-a-glance-the-layers"></a>

## 2. The solution at a glance (the layers)

This is **layered / Clean Architecture** (taught fully in Part 6):

```
                         HTTP / WebSocket clients (the Vue UI, APIM)
                                       │
        ┌──────────────────────────────────────────────────────────┐
        │  CashTrax.Recon.Api          ← entry point (ASP.NET Core)  │  Part 04, 08
        │  Controllers, Middleware, Program.cs, DI wiring            │
        └──────────────────────────────────────────────────────────┘
                                       │ calls interfaces
        ┌──────────────────────────────────────────────────────────┐
        │  CashTrax.Recon.Services     ← business logic              │  Part 06, 07
        │  *Service classes, Hubs (SignalR), MQPubSub (Service Bus), │
        │  Mapper (AutoMapper), AI Match Utils                       │
        └──────────────────────────────────────────────────────────┘
                                       │ calls interfaces
        ┌──────────────────────────────────────────────────────────┐
        │  CashTrax.Recon.Infrastructure ← data access              │  Part 05
        │  CashTraxContext (EF Core DbContext), Repositories         │
        └──────────────────────────────────────────────────────────┘
                                       │ depends on
        ┌──────────────────────────────────────────────────────────┐
        │  CashTrax.Recon.Core         ← the center (no dependencies)│  Part 01, 06
        │  Entities, DTOs, IRepositories (interfaces), Helpers       │
        └──────────────────────────────────────────────────────────┘

        Infrastructure ← file ingest/SFTP support
```

**The golden rule of this architecture:** dependencies point *inward*. `Core` knows about nobody.
`Infrastructure` and `Services` depend on `Core`'s interfaces. `Api` depends on `Services` and
`Infrastructure` only to *wire them together* at startup. This is why the business logic can be tested
and changed without touching the database or the web framework. (Full treatment in Part 6.)

---

<a id="p00-3-the-technology-map-and-which-part-teaches-it"></a>

## 3. The technology map (and which part teaches it)

| Technology / concept | Seen in | Taught in |
|---|---|---|
| C# syntax, types, OOP | everywhere | Part 01 |
| `net10.0`, `.csproj`, NuGet, assemblies, `ImplicitUsings`, `Nullable` | [CashTrax.Recon.Api.csproj](../../CashTrax.Recon/CashTrax.Recon.Api/CashTrax.Recon.Api.csproj) | Part 02 |
| Generics (`Repository<T>`, `IRepository<T>`) | [Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs) | Part 03 |
| LINQ (`Where`, `Select`, `FirstOrDefault`) | [Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs) | Part 03 |
| `async`/`await`, `Task`, `Task.WhenAll` | [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) | Part 03 |
| Delegates, `Func<>`, `Expression<Func<>>`, events | [IRepository.cs](../../CashTrax.Recon/CashTrax.Recon.Core/IRepositories/Base/IRepository.cs) | Part 03 |
| ASP.NET Core hosting & middleware pipeline | [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) | Part 04 |
| Controllers, attribute routing, model binding | [BreaksController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/BreaksController.cs) | Part 04 |
| Dependency Injection (`AddScoped/Transient/Singleton`) | [ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs) | Part 04, 06 |
| EF Core `DbContext` / `DbSet<T>` | [CashTraxContext.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Data/CashTraxContext.cs) | Part 05 |
| Repository pattern, change tracking, `AsNoTracking` | [Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs) | Part 05 |
| Entities & inheritance (`BaseEntity`) | [BaseEntity.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/BaseEntity.cs) | Part 01, 05 |
| DTOs + AutoMapper | `CashTrax.Recon.Services/Mapper`, `Core/DTOs` | Part 06 |
| Azure Service Bus (pub/sub queues) | [Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs) | Part 07 |
| SignalR real-time hubs | [NotificationHub.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/NotificationHub.cs) | Part 07 |
| Background processing (`IHostedService`, `Channel<T>`) | [ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs) | Part 07 |
| JWT Bearer + Azure AD B2C auth | [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) | Part 08 |
| Azure Key Vault secrets | [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) | Part 08 |
| CORS (for the SPA + WebSockets) | [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) | Part 08 |
| Structured logging (Serilog → Blob) | [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) | Part 08 |
| Centralized exception handling middleware | [ExceptionHandlingMiddleware.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Middleware/ExceptionHandlingMiddleware.cs) | Part 04, 08 |
| Statelessness, scaling, queues, idempotency | the whole design | Part 09 |

---

<a id="p00-4-glossary-of-the-most-important-terms-quick-reference"></a>

## 4. Glossary of the most important terms (quick reference)

- **Assembly** — a compiled `.dll`/`.exe` unit. Each project here compiles to one assembly.
- **Entity** — a C# class mapped to a database table (in `Core/Entities`).
- **DTO** (Data Transfer Object) — a class shaped for sending/receiving over the wire, decoupled from entities.
- **Repository** — an object that hides "how to read/write the database" behind a clean interface.
- **Service** — a class holding business logic; orchestrates repositories and other services.
- **DI (Dependency Injection)** — the framework constructs your objects and hands them their dependencies.
- **Middleware** — a piece of the HTTP request pipeline (auth, CORS, error handling, routing).
- **Hub (SignalR)** — a server object clients connect to for real-time, bidirectional messaging.
- **Queue / Service Bus** — durable messaging so work can be handed off and processed asynchronously.
- **Break** — (domain) a record that did not reconcile and needs resolution.

---

<a id="p00-5-prerequisites-setup"></a>

## 5. Prerequisites & setup

- **.NET 10 SDK** (the projects target `net10.0`).
- A C#-aware editor (Visual Studio 2022+, VS Code with C# Dev Kit, or Rider).
- The app reads secrets (DB connection string, Service Bus, JWT) from **Azure Key Vault** at startup
  (see [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs)), so a fully running instance
  needs cloud configuration — but you can *read and learn from* all the code locally without that.

To build the solution:

```bash
cd CashTrax.Recon
dotnet build CashTrax.Recon.Api.sln
```

---


---

<a id="part-01"></a>

# Part 01 — C# Language Fundamentals

> Goal: understand the C# language well enough to read any file in this project with confidence.
> We start from absolute zero and ground every concept in real code from `CashTrax.Recon`.

---

<a id="p01-1-1-what-c-is-and-how-it-runs"></a>

## 1.1 What C# is, and how it runs

**C#** (pronounced "C-sharp") is a **statically typed, object-oriented, compiled** language built by
Microsoft. "Statically typed" means the type of every variable is known at compile time, so the compiler
catches a huge class of mistakes before the program ever runs. "Object-oriented" means the primary way you
organize code is into **classes** that bundle data and behavior.

C# does **not** compile straight to machine code. It compiles to an **Intermediate Language (IL)** stored
in an assembly (`.dll`). At runtime, the **.NET runtime (CLR)** turns IL into native machine code with a
**Just-In-Time (JIT)** compiler. The runtime also provides **garbage collection** (automatic memory
management — you rarely free memory by hand). The full runtime story is Part 02; here we focus on the
*language*.

The smallest unit you'll see at the top of nearly every file in this project:

```csharp
using CashTrax.Recon.Core.Entities;     // import names from another namespace

namespace CashTrax.Recon.Infrastructure.Data;   // declare where THIS code lives

public partial class CashTraxContext : DbContext  // a class
{
    // ... members ...
}
```

- **`namespace`** — a logical container that groups related types and prevents name clashes. In this repo,
  namespaces mirror folders: `CashTrax.Recon.Core.Entities` lives in `Core/Entities`.
- **`using`** — brings the types of another namespace into scope so you can write `DbContext` instead of
  `Microsoft.EntityFrameworkCore.DbContext`. (This project also uses *implicit usings*; see Part 02.)
- **`class`** — the building block of OOP, explained below.

Real example: [CashTraxContext.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Data/CashTraxContext.cs)
uses the **file-scoped namespace** form (`namespace X;` with a semicolon, no braces) — a modern shorthand.
Compare with [BaseEntity.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/BaseEntity.cs), which uses the
older **block-scoped** form (`namespace X { ... }`). Both mean the same thing.

---

<a id="p01-1-2-types-value-types-vs-reference-types"></a>

## 1.2 Types: value types vs. reference types

Everything in C# has a **type**. There are two great families:

- **Value types** hold their data *directly*. Copying them copies the value. Examples: `int`, `long`,
  `bool`, `double`, `decimal`, `DateTime`, `Guid`, `enum`, and `struct`.
- **Reference types** hold a *reference* (a pointer) to data on the heap. Copying the variable copies the
  reference, not the object. Examples: `class`, `interface`, `string`, arrays, `List<T>`.

This distinction matters constantly. When you pass a `BreakTransactionDTO` (a class) into a method and
modify it, the caller sees the change. When you pass an `int`, the callee gets its own copy.

### The common built-in types you'll see in this repo

| Type | Meaning | Example in repo |
|------|---------|-----------------|
| `int` | 32-bit integer | `public int CreatedBy { get; set; }` in [BaseEntity.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/BaseEntity.cs) |
| `long` | 64-bit integer | `IEnumerable<long> ids` in [IRepository.cs](../../CashTrax.Recon/CashTrax.Recon.Core/IRepositories/Base/IRepository.cs) |
| `decimal` | exact base-10 number — **use for money** | balances/amounts in the ledger entities |
| `bool` | `true`/`false` | `SendToAdmin` in the SignalR routing logic |
| `string` | immutable text | `string queueName` in [Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs) |
| `DateTime` | a date+time | `DateTime CreatedDate` in [BaseEntity.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/BaseEntity.cs) |
| `Guid` | a globally unique id | `Guid.NewGuid().ToString()` in [Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs) |

> 💡 **Money rule:** in finance code, amounts use `decimal`, never `double`/`float`. `double` is binary
> floating point and cannot represent `0.1` exactly, which causes rounding errors. `decimal` is base-10 and
> exact for the digits you store — essential in a reconciliation system.

### Nullable types

A value type normally cannot be "missing". `int? UpdatedBy` (note the `?`) means "an `int` **or** `null`".
You see this in [BaseEntity.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/BaseEntity.cs):

```csharp
public int CreatedBy { get; set; }       // always has a value
public DateTime CreatedDate { get; set; }
public int? UpdatedBy { get; set; }      // null until the row is updated
public DateTime? UpdatedDate { get; set; }
```

This models the database perfectly: a row is *created* once (so `CreatedBy`/`CreatedDate` are always set)
but may *never be updated* (so `UpdatedBy`/`UpdatedDate` can be `null`). Nullable **reference** types
(`string?`) are a related but separate feature, enabled by `<Nullable>enable</Nullable>` in the `.csproj`
— covered in Part 03.

---

<a id="p01-1-3-variables-declarations-and-var"></a>

## 1.3 Variables, declarations, and `var`

```csharp
int retries = 3;                       // explicit type
var builder = WebApplication.CreateBuilder(args);   // inferred type
```

`var` does **not** mean "dynamic" or "any type". It tells the compiler "figure out the exact type from the
right-hand side." `builder` above is *exactly* `WebApplicationBuilder` — just written more concisely. The
project uses `var` heavily, e.g. throughout
[Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs):

```csharp
var kvUrl = builder.Configuration["AzureKeyVault:KVURL"];   // string
var secretNames = new List<string>();                       // List<string>
```

Rule of thumb the codebase follows: use `var` when the type is obvious from the right side; spell out the
type when it adds clarity.

### `const` and `readonly`

- `const` — a compile-time constant, baked into the code. `private const int Max = 3;`
- `readonly` — set once (in the field declaration or constructor), then immutable. This is the dominant
  pattern for injected dependencies. From [Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs):

  ```csharp
  private readonly ServiceBusClient _serviceBusClient;   // assigned in ctor, never reassigned
  ```

The leading underscore (`_serviceBusClient`) is a widely-used naming convention for **private fields**.
You'll see it everywhere in this project.

---

<a id="p01-1-4-operators-control-flow-and-expressions"></a>

## 1.4 Operators, control flow, and expressions

### Conditionals

```csharp
if (builder.Environment.IsDevelopment())
{
    // dev-only auth
}
else
{
    // real JWT auth
}
```

That exact `if/else` drives the auth setup in
[Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs): localhost uses a fake handler, everything
else uses real JWT validation. This is a clean example of branching on *environment*.

### `switch`

[ExceptionHandlingMiddleware.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Middleware/ExceptionHandlingMiddleware.cs)
maps exception types to HTTP status codes with a `switch`:

```csharp
switch (ex)
{
    case UnauthorizedAccessException _:
        statusCode = (int)HttpStatusCode.Forbidden;
        userMessage = "You do not have permission to access this resource.";
        errorCode = "CT-403";
        break;
}
```

This is **pattern matching** — `case UnauthorizedAccessException _` matches when `ex` *is* that type.
Modern C# also has the `switch` *expression* form (`x switch { ... }`), covered in Part 03.

### Loops

```csharp
foreach (var secretProperties in secretClient.GetPropertiesOfSecretsAsync())   // see §1.10 await foreach
    secretNames.Add(secretProperties.Name);

foreach (Expression<Func<T, object>> navigationProperty in navigationProperties)
    dbQuery = dbQuery.Include<T, object>(navigationProperty);   // Repository.cs
```

`foreach` iterates any **enumerable** (anything implementing `IEnumerable<T>`). The second example is from
[Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs).
`for` and `while` exist too but `foreach` dominates idiomatic C#.

### The null-related operators (you will see these constantly)

| Operator | Name | Meaning | Example in repo |
|---|---|---|---|
| `?.` | null-conditional | call only if not null, else `null` | `Context.GetHttpContext()?.Request` |
| `??` | null-coalescing | "left, unless null, then right" | `configuration.GetSection(...).Get<string[]>() ?? new[] {...}` (Program.cs) |
| `??=` | null-coalescing assign | assign only if currently null | — |
| `!` | null-forgiving | "trust me, not null" | `entityType.FindPrimaryKey()!` (Repository.cs) |

The `?? new[] { ... }` in [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) is a perfect
real example: "use configured CORS origins, but if none are configured, fall back to these defaults."

---

<a id="p01-1-5-methods-functions"></a>

## 1.5 Methods (functions)

A **method** is a named, callable block of code with a signature: access modifier, return type, name,
parameters.

```csharp
public int GetSatusIDByName(string status)   // returns int, takes a string
{
    var _status = _cashTraxContext.Statuses
        .FirstOrDefault(x => x.Description.ToLower() == status.ToLower());

    if (_status == null)
        throw new Exception($"Status not found for: {status}");

    return _status.Id;
}
```

(From [Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs).)
Things to notice:

- **`$"..."`** is **string interpolation** — values inside `{ }` are inserted into the string. Hugely
  common in this codebase, especially for log messages and exceptions.
- A method that returns `void` returns nothing.
- Methods can be `async` and return `Task`/`Task<T>` (see §1.10).

### Parameters: `params`, optional, named

[IRepository.cs](../../CashTrax.Recon/CashTrax.Recon.Core/IRepositories/Base/IRepository.cs) shows a
**`params`** array — a variable number of arguments:

```csharp
IQueryable<T> GetQueryableList(
    Func<T, bool> condition,
    params Expression<Func<T, object>>[] navigationProperties);
```

Callers can pass zero, one, or many navigation properties: `GetQueryableList(cond, x => x.A, x => x.B)`.

[Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs) shows an **optional
parameter** with a default:

```csharp
public Task PublishAsync(string queueName, ParamsToPublish message,
    CancellationToken cancellationToken = default)   // can be omitted by caller
```

### Expression-bodied members

When a method is one expression, `=>` replaces `{ return ...; }`. Again from `Publisher`:

```csharp
public void Publish(string queueName, ParamsToPublish message)
    => PublishAsync(queueName, message).GetAwaiter().GetResult();
```

This is exactly equivalent to a body that does `{ PublishAsync(...).GetAwaiter().GetResult(); }`.

---

<a id="p01-1-6-classes-objects-and-members"></a>

## 1.6 Classes, objects, and members

A **class** is a blueprint; an **object** is an instance created with `new`. A class holds **members**:

- **Fields** — variables that store state (`private readonly ServiceBusClient _serviceBusClient;`).
- **Properties** — smart fields with get/set accessors (see §1.7).
- **Methods** — behavior.
- **Constructors** — special methods that initialize a new object.

### Constructors and dependency injection

This project almost never uses `new` to create services. Instead the framework constructs them and passes
dependencies into the **constructor** — this is **constructor injection** (Part 04/06). The canonical shape,
from [BreaksController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/BreaksController.cs):

```csharp
public class BreaksController : ControllerBase
{
    private readonly ILogger<BreaksController> _logger;
    private readonly IBreaksService _breaksService;

    public BreaksController(ILogger<BreaksController> logger, IBreaksService breaksService)
    {
        _logger = logger;             // store what the framework handed us
        _breaksService = breaksService;
    }
}
```

The controller **declares what it needs** (a logger, a breaks service) as constructor parameters and saves
them into `readonly` fields. It never builds them. That's DI: the *consumer* doesn't decide *which*
implementation it gets — the startup wiring does. Notice it depends on the **interface** `IBreaksService`,
not the concrete class; that's what makes it swappable and testable.

[Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs) shows constructor
**validation**:

```csharp
public Publisher(ServiceBusClient serviceBusClient)
{
    ArgumentNullException.ThrowIfNull(serviceBusClient);   // fail fast if misconfigured
    _serviceBusClient = serviceBusClient;
}
```

`ArgumentNullException.ThrowIfNull` is the modern, terse way to guard against a `null` dependency.

---

<a id="p01-1-7-properties-the-most-common-member-in-the-model"></a>

## 1.7 Properties (the most common member in the model)

A **property** looks like a field to callers but is backed by `get`/`set` methods. The auto-implemented
form (`{ get; set; }`) generates the backing field for you. The entities in this project are essentially
bags of properties — look at
[BaseEntity.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/BaseEntity.cs):

```csharp
public class BaseEntity
{
    public int CreatedBy { get; set; }
    public DateTime CreatedDate { get; set; }
    public int? UpdatedBy { get; set; }
    public DateTime? UpdatedDate { get; set; }
}
```

EF Core maps each such property to a database column (Part 05). Properties also appear on the DbContext as
**`DbSet<T>`** "tables", e.g. in
[CashTraxContext.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Data/CashTraxContext.cs):

```csharp
public virtual DbSet<Activity> Activities { get; set; }
public virtual DbSet<AdjustmentLedger> AdjustmentLedgers { get; set; }
```

(`virtual` here lets EF/mocking frameworks override these — see §1.9.)

Variations you'll meet: read-only (`{ get; }`), computed (`get => First + " " + Last;`), and
init-only (`{ get; init; }`, settable only during object creation).

---

<a id="p01-1-8-inheritance-base-and-override"></a>

## 1.8 Inheritance, `base`, and `override`

A class can **inherit** from one base class, gaining its members, with `: BaseClass`. The entities use this
so every table-backed class gets the audit columns for free:

```csharp
public class SomeEntity : BaseEntity   // now also has CreatedBy/CreatedDate/...
{
    public int Id { get; set; }
    // entity-specific properties
}
```

The DbContext itself inherits from EF Core's `DbContext`:

```csharp
public partial class CashTraxContext : DbContext { ... }
```

(`partial` means the class definition is split across files —
[CashTraxContext.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Data/CashTraxContext.cs) and
`CashTraxContextPartial.cs` — and the compiler merges them. Common when part of a class is tool-generated
and part is hand-written.)

### Calling and overriding the base

The SignalR hub in
[NotificationHub.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/NotificationHub.cs) inherits from
`Hub` and **overrides** lifecycle methods, still calling the base implementation:

```csharp
public class NotificationHub : Hub
{
    public override async Task OnConnectedAsync()
    {
        // ... our logic: read userId, add to a group ...
        await base.OnConnectedAsync();   // run the framework's logic too
    }
}
```

- `override` — replace a `virtual`/`abstract` method from the base.
- `base.X()` — call the base class's version.

The dev auth handler in [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) inherits from
`AuthenticationHandler<AuthenticationSchemeOptions>` and overrides `HandleAuthenticateAsync()` — the same
mechanism powering ASP.NET's extensibility.

---

<a id="p01-1-9-interfaces-the-backbone-of-this-codebase"></a>

## 1.9 Interfaces (the backbone of this codebase)

An **interface** is a **contract**: a list of members a class promises to provide, with no implementation.
It's the single most important OOP tool in this project. Look at
[IRepository.cs](../../CashTrax.Recon/CashTrax.Recon.Core/IRepositories/Base/IRepository.cs):

```csharp
public interface IRepository<T> where T : class
{
    Task<IReadOnlyList<T>> GetAllAsync();
    Task<T> GetByIdAsync(int id);
    Task<T> AddAsync(T entity);
    Task<T> UpdateAsync(T entity);
    Task DeleteAsync(int id);
    // ...
}
```

It says *what* a repository can do, not *how*. The concrete
[Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs)
provides the *how* using EF Core:

```csharp
public class Repository<T> : IRepository<T> where T : class { /* EF Core code */ }
```

**Why this matters so much:**

1. **Decoupling** — `BreaksController` depends on `IBreaksService`, not the concrete `BreaksService`. You
   can swap implementations without touching the controller.
2. **The Dependency Inversion Principle** — high-level code (Services) and low-level code (data access)
   both depend on *abstractions* defined in `Core`. That's literally why the `IRepositories` interfaces
   live in `Core` while their implementations live in `Infrastructure`.
3. **Testability** — in a unit test you pass a fake `IBreaksService`; no database required.
4. **DI registration** — every line in
   [ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs)
   maps an interface to a class: `services.AddTransient<IReconService, ReconService>();` — "when someone
   asks for `IReconService`, give them a `ReconService`."

> **Interface vs. abstract class:** an interface is a pure contract (a type can implement many). An abstract
> class can carry shared implementation but a type can inherit only one. This project uses interfaces for
> contracts (`I...`) and a plain base class (`BaseEntity`) for shared data.

By convention C# interfaces start with `I`: `IRepository`, `IBreaksService`, `IPublisher`,
`IReconNotificationHubService`.

---

<a id="p01-1-10-a-first-look-at-async-await-deepened-in-part-03"></a>

## 1.10 A first look at `async`/`await` (deepened in Part 03)

Almost every method that talks to the database, the network, Service Bus, or SignalR is **asynchronous**.
You must recognize the pattern now even though Part 03 explains the machinery.

```csharp
public async Task<T> AddAsync(T entity)
{
    await _cashTraxContext.Set<T>().AddAsync(entity);
    await _cashTraxContext.SaveChangesAsync();
    return entity;
}
```

- **`async`** marks a method as asynchronous.
- It returns **`Task`** (no value) or **`Task<T>`** (a future value of type `T`).
- **`await`** says "start this operation; while it runs, free this thread to do other work; resume here when
  it finishes." It does *not* block a thread waiting.

Why it matters: a web server handles many requests at once. While one request waits on the database, the
thread should serve others. `async/await` is how this server stays responsive under load (Part 09 connects
this to scalability).

`Program.cs` also shows two advanced forms:

```csharp
await foreach (var secretProperties in secretClient.GetPropertiesOfSecretsAsync()) { ... }  // async stream
await Task.WhenAll(secretTasks);   // run many tasks concurrently, wait for all
```

`Task.WhenAll` fetches *all* Key Vault secrets in parallel instead of one-at-a-time — a real performance
technique used during startup.

---

<a id="p01-1-11-collections-you-ll-see-everywhere"></a>

## 1.11 Collections you'll see everywhere

| Type | What it is | Example |
|---|---|---|
| `List<T>` | growable array | `new List<string>()` in Program.cs |
| `T[]` | fixed-size array | `claims` in the dev auth handler |
| `IEnumerable<T>` | "something you can `foreach`" (lazy) | `IEnumerable<long> ids` |
| `IReadOnlyList<T>` | a list callers can't mutate | return type of `GetAllAsync()` |
| `IQueryable<T>` | a query that runs in the **database**, not memory | `GetQueryableList` |
| `Dictionary<K,V>` | key→value map | secret name → value storage |
| `Channel<T>` | thread-safe producer/consumer queue | `Channel.CreateUnbounded<...>()` (Part 07) |

The difference between `IEnumerable<T>`/`List<T>` (runs in memory) and **`IQueryable<T>`** (translated to
SQL and run in the database) is a recurring source of bugs and is treated carefully in Part 05. Returning an
`IReadOnlyList<T>` (as `GetAllAsync` does) signals "this is a result you read, not a collection you edit."

---

<a id="p01-1-12-exceptions-and-error-handling"></a>

## 1.12 Exceptions and error handling

An **exception** is a thrown object representing an error; a `try/catch` block handles it.

```csharp
try
{
    await _next(context);          // run the rest of the pipeline
}
catch (Exception ex)
{
    await HandleExceptionAsync(context, ex);   // turn it into a clean JSON error
}
```

(From [ExceptionHandlingMiddleware.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Middleware/ExceptionHandlingMiddleware.cs).)
This is the *right* place for a broad catch: a single piece of middleware wraps the entire request so any
unhandled exception becomes a controlled HTTP 500 with a code like `CT-500`, instead of leaking a stack
trace.

### ⚠️ An anti-pattern that exists in this repo — learn to spot it

[Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs) contains:

```csharp
catch (Exception ex)
{
    throw ex;     // ❌ BAD: this resets the stack trace
}
```

`throw ex;` **rethrows** the exception but **erases the original stack trace**, so your logs point at the
repository instead of the real source. The correct forms are:

```csharp
catch (Exception ex)
{
    _logger.LogError(ex, "...");   // log with context
    throw;                          // ✅ rethrow, preserving the original stack trace
}
```

Also note several `catch` blocks in that file do nothing but rethrow — they add no value and could be
removed entirely. Recognizing this is part of "reading code critically," which this course wants to teach.
(Part 08 covers the right exception strategy.)

### Throwing

```csharp
throw new Exception($"Status not found for: {status}");
ArgumentNullException.ThrowIfNull(serviceBusClient);
throw new ArgumentException("Queue name must be provided.", nameof(queueName));
```

`nameof(queueName)` produces the string `"queueName"` at compile time — refactor-safe, since renaming the
parameter updates the string automatically. Prefer **specific** exception types (`ArgumentException`,
`InvalidOperationException`) over the generic `Exception` so callers can react meaningfully.

---

<a id="p01-1-13-enums"></a>

## 1.13 Enums

An **enum** is a named set of integer constants — perfect for a fixed list of options. This project uses
them for domain categories, e.g. in
[BreaksController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/BreaksController.cs):

```csharp
var type = LedgerTypesEnum.Cash.ToString();      // "Cash"
var type = LedgerTypesEnum.Custody.ToString();   // "Custody"
```

`LedgerTypesEnum` is far clearer and safer than passing the magic strings `"Cash"`/`"Custody"` around: the
compiler checks the name, and you get IntelliSense. `.ToString()` converts the enum member to its name when
a string is needed.

---

<a id="p01-1-14-static-members-and-classes"></a>

## 1.14 Static members and classes

`static` members belong to the **type**, not to any instance — there's exactly one, shared.

- A **static class** can't be instantiated; it's a container for helpers. This project's
  `ServiceCollectionExtension` is static:

  ```csharp
  public static class ServiceCollectionExtension
  {
      public static void RegisterServices(this IServiceCollection services) { ... }
  }
  ```

- The **`this IServiceCollection services`** first parameter makes `RegisterServices` an **extension
  method**: it *appears* to be a method on `IServiceCollection`, so `Program.cs` can call
  `builder.Services.RegisterServices();`. The entire .NET configuration API (`AddScoped`, `AddDbContext`,
  `UseSqlServer`, `AddJwtBearer`...) is built from extension methods. (`AzureHelper.Initialize(...)` in
  Program.cs is another static utility call.)

> ⚠️ Static **state** is shared across all requests and threads. The course will warn (Part 09) that mutable
> static state is a classic source of concurrency bugs in a web server. Static *methods* that don't touch
> shared mutable state are perfectly safe.

---

<a id="p01-1-15-comments-regions-and-xml-docs"></a>

## 1.15 Comments, regions, and XML docs

```csharp
// single-line comment
/* multi-line comment */

/// <summary>
/// Self-hosted SignalR hub for real-time notifications.
/// </summary>
```

The triple-slash **XML doc comments** (seen extensively in
[NotificationHub.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/NotificationHub.cs) and on the
`DevAuthHandler` in Program.cs) are special: tooling reads them for IntelliSense tooltips and can generate
API documentation. `#region ... #endregion` (used in Program.cs around the commented-out middleware) just
lets editors collapse a block — purely cosmetic.

---

<a id="p01-1-16-putting-the-language-together-read-this-real-method"></a>

## 1.16 Putting the language together: read this real method

You now know enough to fully read this method from
[Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs):

```csharp
private async Task SendAsync<T>(string queueName, T message, CancellationToken cancellationToken)
{
    if (string.IsNullOrWhiteSpace(queueName))
        throw new ArgumentException("Queue name must be provided.", nameof(queueName));

    ArgumentNullException.ThrowIfNull(message);

    var messageString = JsonConvert.SerializeObject(message);     // object → JSON text
    var body = Encoding.UTF8.GetBytes(messageString);             // text → bytes
    var serviceBusMessage = new ServiceBusMessage(body)
    {
        ContentType = "application/json",
        MessageId = Guid.NewGuid().ToString()                     // unique id (idempotency, Part 09)
    };

    await using var sender = _serviceBusClient.CreateSender(queueName);
    await sender.SendMessageAsync(serviceBusMessage, cancellationToken);
}
```

Concept checklist, all from Part 01 (+ a preview of 03/07):

- `private async Task SendAsync<T>(...)` — a **generic** (`<T>`), **async** method returning `Task`.
- **Guard clauses** throwing specific exceptions (`ArgumentException`, `ArgumentNullException`).
- `var` with obvious right-hand types.
- **Object initializer** syntax: `new ServiceBusMessage(body) { ContentType = ..., MessageId = ... }`.
- `Guid.NewGuid()` — a value type producing a unique id.
- **`await using`** — disposes the `sender` asynchronously when the block ends (the `IDisposable`/`using`
  pattern, Part 03).
- `await` on the network send so the thread isn't blocked.

If you can read that method comfortably, you've absorbed Part 01.

---

<a id="p01-1-17-check-yourself"></a>

## 1.17 Check yourself

1. Why does `BaseEntity` make `UpdatedBy` an `int?` but `CreatedBy` a plain `int`?
2. In `BreaksController`, why is the field typed `IBreaksService` (an interface) rather than `BreaksService`?
3. What's wrong with `catch (Exception ex) { throw ex; }` in `Repository.cs`, and what should it be?
4. Why must monetary amounts use `decimal` instead of `double`?
5. What does the `this` keyword do in `public static void RegisterServices(this IServiceCollection services)`?
6. What's the difference between `IEnumerable<T>`, `IReadOnlyList<T>`, and `IQueryable<T>`?
7. In `OnConnectedAsync`, why does the hub call `await base.OnConnectedAsync();`?

<details><summary>Answers</summary>

1. A row is always created (so `CreatedBy` always has a value) but may never be updated (so `UpdatedBy` can
   be `null`). `int?` models "optional integer".
2. To depend on an abstraction, not a concrete type — enabling DI to supply the implementation, easy
   swapping, and unit testing with fakes (Dependency Inversion).
3. `throw ex;` resets the stack trace to the rethrow line, hiding the real origin. Use bare `throw;`
   (ideally after logging).
4. `double` is binary floating point and can't represent decimal fractions like `0.1` exactly, causing
   cumulative rounding errors — unacceptable for money. `decimal` is exact base-10.
5. It makes the method an **extension method**, so it can be called as if it were defined on
   `IServiceCollection`: `services.RegisterServices()`.
6. `IEnumerable<T>` = lazily iterable in memory; `IReadOnlyList<T>` = an indexable list you can't mutate;
   `IQueryable<T>` = a query translated to SQL and executed in the database.
7. So the framework's own connection-tracking logic still runs after the hub adds its custom group logic;
   overriding shouldn't *replace* essential base behavior.
</details>

---


---

<a id="part-02"></a>

# Part 02 — .NET Platform, Runtime & Project System

> Goal: understand the platform the language runs on — what ".NET 10" means, how projects, assemblies,
> NuGet packages, and configuration fit together, and what actually happens when this API boots.

---

<a id="p02-2-1-what-net-actually-is"></a>

## 2.1 What ".NET" actually is

"C#" is the language. **.NET** is the *platform* it runs on. .NET has four pieces you should hold in your head:

1. **The runtime (CLR — Common Language Runtime).** Loads your compiled IL, JIT-compiles it to native code,
   and manages memory via the **garbage collector (GC)**. You allocate objects with `new`; the GC frees
   them when nothing references them. This is why C# has no manual `free()`.
2. **The Base Class Library (BCL).** The huge standard library: `string`, `List<T>`, `DateTime`, `Task`,
   `System.Text.Json`, file/network I/O, LINQ, etc. When you write `using System.Text;` you're reaching into
   the BCL.
3. **The SDK & tooling.** The `dotnet` CLI, the compiler (Roslyn), the build system (MSBuild), and project
   templates. `dotnet build`, `dotnet run`, `dotnet ef` all come from here.
4. **App frameworks built on top.** This project uses **ASP.NET Core** (web) and **EF Core** (data) —
   they're libraries on top of the runtime, not part of the runtime itself.

Modern .NET (5, 6, 7, 8, 9, **10**) is one unified, cross-platform, open-source product. It runs on Windows,
Linux, and macOS. This matters for this repo: the API csproj sets
`<DockerDefaultTargetOS>Linux</DockerDefaultTargetOS>`
([CashTrax.Recon.Api.csproj](../../CashTrax.Recon/CashTrax.Recon.Api/CashTrax.Recon.Api.csproj)) — it's
built on Windows but deployed in **Linux containers**. The same IL runs on both because the runtime
abstracts the OS away.

> **"Modern .NET" vs. ".NET Framework":** the old **.NET Framework** (v4.x) is Windows-only and legacy.
> Everything here is **modern .NET** (`net10.0`), the cross-platform line. Don't confuse them.

---

<a id="p02-2-2-the-target-framework-net10-0"></a>

## 2.2 The target framework: `net10.0`

Open [CashTrax.Recon.Api.csproj](../../CashTrax.Recon/CashTrax.Recon.Api/CashTrax.Recon.Api.csproj):

```xml
<Project Sdk="Microsoft.NET.Sdk.Web">
  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
    <UserSecretsId>cf303528-3089-48dc-a83d-017399cc9ab4</UserSecretsId>
    <DockerDefaultTargetOS>Linux</DockerDefaultTargetOS>
  </PropertyGroup>
  ...
</Project>
```

- **`Sdk="Microsoft.NET.Sdk.Web"`** — this is a *web* project; the SDK brings in ASP.NET Core build logic,
  the web server (Kestrel), and the ability to run as a service. The other three projects use plain
  `Microsoft.NET.Sdk` (class libraries).
- **`<TargetFramework>net10.0</TargetFramework>`** — the **TFM (Target Framework Moniker)**. It pins which
  runtime/BCL version this code is compiled against. All five projects must agree on a compatible TFM to
  reference each other.
- **`<Nullable>enable</Nullable>`** — turns on **nullable reference types** (Part 03). The compiler now
  tracks which references may be `null` and warns if you risk a `NullReferenceException`. This is why you
  see `string?` vs `string`, and the `!` "null-forgiving" operator in
  [Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs).
- **`<ImplicitUsings>enable</ImplicitUsings>`** — auto-imports a curated set of common namespaces
  (`System`, `System.Linq`, `System.Collections.Generic`, `System.Threading.Tasks`, and for web SDK,
  ASP.NET ones). That's why `Program.cs` uses `List<>`, `Task`, `TimeSpan`, `Guid` etc. **without** a
  matching `using`. Less boilerplate; the cost is it's less obvious where a type comes from.
- **`<UserSecretsId>`** — links the project to a **user-secrets** store (a JSON file outside the repo) so
  developers keep local secrets off disk-in-git. In production this project uses **Key Vault** instead
  (§2.7).

---

<a id="p02-2-3-projects-assemblies-and-references"></a>

## 2.3 Projects, assemblies, and references

Each `.csproj` compiles to **one assembly** (a `.dll`). This solution has five:

| Project | SDK | Compiles to | Role |
|---|---|---|---|
| `CashTrax.Recon.Core` | class lib | `CashTrax.Recon.Core.dll` | entities, DTOs, interfaces — **no dependencies** |
| `CashTrax.Recon.Infrastructure` | class lib | `...Infrastructure.dll` | EF Core, repositories |
| `CashTrax.Recon.Services` | class lib | `...Services.dll` | business logic, messaging, hubs |
| `CashTrax.Recon.Api` | web | `...Api.dll` | HTTP entry point + DI wiring |
| `CashTrax.FileInterface.Infrastructure` | class lib | `...dll` | file/SFTP ingest |

The Api csproj declares which assemblies it references:

```xml
<ItemGroup>
  <ProjectReference Include="..\CashTrax.Recon.Infrastructure\CashTrax.Recon.Infrastructure.csproj" />
  <ProjectReference Include="..\CashTrax.Recon.Services\CashTrax.Recon.Services.csproj" />
</ItemGroup>
```

**`<ProjectReference>`** means "I depend on this other project; build it first and let me use its public
types." Notice the **direction** of references — it *is* the architecture:

```
Api  ──▶ Services ──▶ Infrastructure ──▶ Core
 └────────────────────────────────────▶ Core
```

`Core` references nothing. Everyone references `Core`. Nobody references `Api`. A reference is a one-way
arrow, and the compiler **forbids cycles** — you literally cannot make `Core` depend on `Infrastructure`,
which is what physically enforces the Clean Architecture rule "dependencies point inward" (Part 06).

A `.sln` (solution) file —
[CashTrax.Recon.Api.sln](../../CashTrax.Recon/CashTrax.Recon.Api.sln) — just groups projects so the IDE and
`dotnet build` can build them together.

---

<a id="p02-2-4-nuget-packages-third-party-dependencies"></a>

## 2.4 NuGet packages (third-party dependencies)

`<PackageReference>` pulls in external libraries from **NuGet** (the .NET package gallery). Versions are
pinned for reproducible builds. The Api project's packages tell you almost the entire tech stack at a glance:

```xml
<PackageReference Include="Azure.Messaging.ServiceBus" Version="7.20.1" />        <!-- queues (Part 07) -->
<PackageReference Include="Azure.Security.KeyVault.Secrets" Version="4.9.0" />     <!-- secrets (Part 08) -->
<PackageReference Include="Microsoft.AspNetCore.Authentication.JwtBearer" .../>    <!-- auth (Part 08) -->
<PackageReference Include="Microsoft.Azure.SignalR" Version="1.33.0" />            <!-- realtime (Part 07) -->
<PackageReference Include="Microsoft.EntityFrameworkCore.SqlServer" .../>          <!-- data (Part 05) -->
<PackageReference Include="Serilog.AspNetCore" Version="10.0.0" />                 <!-- logging (Part 08) -->
<PackageReference Include="Swashbuckle.AspNetCore" Version="10.1.7" />             <!-- Swagger/OpenAPI -->
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />                    <!-- JSON -->
<PackageReference Include="SSH.NET" Version="2025.1.0" />                          <!-- SFTP file transfer -->
<PackageReference Include="PdfSharpCore" /> <PackageReference Include="SixLabors.ImageSharp" />  <!-- docs/images -->
```

Some special package settings worth understanding:

```xml
<PackageReference Include="Microsoft.EntityFrameworkCore.Tools" Version="10.0.5">
  <PrivateAssets>all</PrivateAssets>
  <IncludeAssets>runtime; build; native; contentfiles; analyzers; buildtransitive</IncludeAssets>
</PackageReference>
```

`<PrivateAssets>all</PrivateAssets>` means "this is a *build-time-only* tool (it powers
`dotnet ef migrations`); don't flow it to projects that reference me." That keeps design-time tooling out of
the runtime footprint.

> **Two JSON libraries?** This repo uses *both* `Newtonsoft.Json` (`JsonConvert`, seen in
> [Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs) and
> [BreaksController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/BreaksController.cs)) and the
> built-in `System.Text.Json` (`JsonSerializer`, seen in
> [ExceptionHandlingMiddleware.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Middleware/ExceptionHandlingMiddleware.cs)
> and the `AddJsonOptions`/`UtcDateTimeConverter` in Program.cs). That's common in real systems — legacy code
> on Newtonsoft, newer code on the built-in serializer. Knowing *which* is in play matters because they have
> different attributes and behaviors (Part 04/06).

---

<a id="p02-2-5-the-build-run-pipeline"></a>

## 2.5 The build & run pipeline

What `dotnet build` does, end to end:

1. **Restore** — read every `<PackageReference>`/`<ProjectReference>` and download/resolve dependencies into
   a local cache (`obj/`).
2. **Compile** — the Roslyn compiler turns `.cs` files into IL inside one `.dll` per project, respecting
   reference order (Core first, Api last).
3. **Output** — assemblies + dependencies land in `bin/Debug/net10.0/` (or `Release`).

Useful commands:

```bash
dotnet restore                              # resolve packages
dotnet build CashTrax.Recon.Api.sln         # build everything
dotnet run --project CashTrax.Recon.Api     # build + launch the web host
dotnet test                                 # run test projects (the _ftest folder)
```

`Debug` builds include debugging symbols and skip optimizations; `Release` builds are optimized for
production. The `azure-pipelines.yml` files at the repo root define the **CI/CD** that builds and deploys
this — restore → build → test → publish container → deploy (Part 09 touches on CI/CD).

---

<a id="p02-2-6-the-application-entry-point-and-the-generic-host"></a>

## 2.6 The application entry point and the Generic Host

A .NET program starts at a single entry point. With **top-level statements** (C# 9+), there's no visible
`Main` method — the code at the top of
[Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) *is* `Main`. The shape is the standard
ASP.NET Core **minimal hosting** model:

```csharp
var builder = WebApplication.CreateBuilder(args);   // 1. create the host builder

// 2. CONFIGURE SERVICES — register everything in the DI container
builder.Services.AddDbContext<CashTraxContext>(...);
builder.Services.AddSignalR(...);
builder.Services.AddControllers();
builder.Services.RegisterServices();                // our extension method
// ...

var app = builder.Build();                          // 3. build the app

// 4. CONFIGURE THE MIDDLEWARE PIPELINE (order matters! — Part 04)
app.UseHttpsRedirection();
app.UseRouting();
app.UseCors(cashtraxuiOrigins);
app.UseAuthentication();
app.UseAuthorization();
app.UseWebSockets();
app.MapHub<NotificationHub>("/client");
app.MapControllers();

app.Run();                                          // 5. start listening (blocks here)
```

Two distinct phases you must internalize:

- **Phase A — "Add" (service registration).** You populate the **DI container** with `builder.Services.Add...`.
  Nothing is *running* yet; you're describing what's available and with what lifetime.
- **Phase B — "Use/Map" (pipeline + endpoints).** After `builder.Build()`, you assemble the request pipeline.
  Order is significant (CORS before auth, routing before mapping). `app.Run()` then starts the **Kestrel**
  web server and blocks the main thread, serving requests until shutdown.

This builder/host model is the **Generic Host** — it also wires up configuration, logging, and the lifetime
of **hosted background services** (Part 07).

---

<a id="p02-2-7-configuration-secrets-where-settings-come-from"></a>

## 2.7 Configuration & secrets (where settings come from)

.NET configuration is **layered**: it merges multiple sources into one `IConfiguration`, with later sources
overriding earlier ones. Typical order: `appsettings.json` → `appsettings.{Environment}.json` →
environment variables → user secrets → command line. You read values by key:

```csharp
var kvUrl = builder.Configuration["AzureKeyVault:KVURL"];                       // single value
var origins = configuration.GetSection("CashTraxUIUrls").Get<string[]>();       // bound to an array
```

(Both from [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs).) The colon `:` navigates nested
JSON sections.

**Environments.** `builder.Environment.IsDevelopment()` reads the `ASPNETCORE_ENVIRONMENT` variable
(`Development`, `UAT`, `Production`). This project branches heavily on it — dev gets a fake auth handler and
detailed SignalR errors; production gets real JWT validation. Driving behavior off the environment, not
off hard-coded flags, is a core configuration discipline.

**Secrets via Key Vault.** Real credentials (DB connection string, Service Bus, JWT settings) are **not** in
config files. At startup, Program.cs authenticates to **Azure Key Vault** and pulls every secret into an
in-memory `SecretService`:

```csharp
var credential = new ClientSecretCredential(
    builder.Configuration["AzureKeyVault:TenantId"],
    builder.Configuration["AzureKeyVault:ClientId"],
    builder.Configuration["AzureKeyVault:ClientSecret"]);
var secretClient = new SecretClient(new Uri(kvUrl), credential);

await foreach (var secretProperties in secretClient.GetPropertiesOfSecretsAsync())
    secretNames.Add(secretProperties.Name);

var secretTasks = secretNames.Select(async name => {
    KeyVaultSecret secret = await secretClient.GetSecretAsync(name);
    secretService.SetSecret(name, secret.Value);
});
await Task.WhenAll(secretTasks);          // fetch all secrets in parallel
```

Then real config is read from `secretService.GetSecret("CashTraxDB")`, `GetSecret("ServiceBusConnectionString")`,
etc. The security implications (and a subtle bootstrapping question — the bootstrap credentials themselves
come from plain config) are discussed in Part 08.

---

<a id="p02-2-8-the-dependency-injection-container-the-platform-s-spine"></a>

## 2.8 The Dependency Injection container (the platform's spine)

This is platform-level, not just an ASP.NET feature, so it belongs here. The DI **container** is a registry:
you tell it "for interface X, build implementation Y, and keep it alive for *this* long," and from then on it
**constructs your objects and their dependencies for you** (recursively).

Three **lifetimes**, all used in this project (see
[ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs) and
[Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs)):

| Lifetime | One instance per… | Use for | Example in repo |
|---|---|---|---|
| **Singleton** | the whole app | stateless, expensive, thread-safe shared objects | `ServiceBusClient`, `SecretService`, `WebSocketManager`, `Channel<T>` |
| **Scoped** | one HTTP request | per-request work, esp. anything using `DbContext` | `IReconNotificationHubService`, `IPublisher`, `IAIPayloadBuilder` |
| **Transient** | every injection | lightweight stateless services | most `I...Service`/`I...Repository` pairs |

Examples:

```csharp
builder.Services.AddSingleton(secretService);                              // one for the app's life
builder.Services.AddDbContext<CashTraxContext>(...);                       // scoped by default
builder.Services.AddScoped<IPublisher, Publisher>();
services.AddTransient<IReconService, ReconService>();                      // a fresh one each time
```

**Why lifetime matters (a real trap):** `DbContext` is **not thread-safe** and is registered **scoped** (per
request). If you inject a scoped `DbContext` into a **singleton**, the singleton captures the *first*
request's context forever — a classic "captive dependency" bug that corrupts data under load. The container's
job is to get this right; your job is to register lifetimes correctly. Part 04 and Part 09 revisit this.

`AddHttpClient<IJobServiceClient, JobServiceClient>()` is a specialized registration that hands the client a
properly pooled `HttpClient` (avoiding socket exhaustion) — note how
[ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs) uses it
instead of a plain `AddTransient`.

---

<a id="p02-2-9-how-a-request-flows-through-the-platform-preview"></a>

## 2.9 How a request flows through the platform (preview)

Tie it together. When the Vue UI calls `GET /api/Breaks/AllBreaks?model=...`:

1. **Kestrel** (the .NET web server) accepts the HTTP request.
2. The **middleware pipeline** runs in order: HTTPS redirect → routing → CORS → authentication →
   authorization (Part 04/08).
3. Routing matches the URL to `BreaksController.GetBreaks`.
4. The DI container **constructs `BreaksController`**, resolving its constructor dependencies
   (`ILogger<BreaksController>`, `IBreaksService` → `BreaksService` → `IBreaksRepository` → `BreaksRepository`
   → `CashTraxContext`) — an entire object graph built for you, with correct lifetimes.
5. The action runs, returns an `ActionResult<...>`, which the framework **serializes to JSON** (using the
   configured converters) and writes to the response.
6. The GC eventually reclaims the per-request objects.

Every layer of this course explains one part of that journey. The platform (this part) is what makes steps
1, 4, 5, and 6 happen *for* you.

---

<a id="p02-2-10-check-yourself"></a>

## 2.10 Check yourself

1. What's the difference between the **runtime**, the **BCL**, the **SDK**, and **ASP.NET Core**?
2. What does `<ImplicitUsings>enable</ImplicitUsings>` change, and why can `Program.cs` use `List<>` and
   `Task` without a `using`?
3. Why is it *impossible* for `CashTrax.Recon.Core` to reference `CashTrax.Recon.Infrastructure`, and why is
   that a good thing?
4. Where do production secrets like the DB connection string come from in this app — and where do the
   credentials to fetch them come from?
5. Give a concrete bug that happens if you register `CashTraxContext` (scoped) but inject it into a singleton.
6. What are the two phases in `Program.cs`, separated by `builder.Build()`?

<details><summary>Answers</summary>

1. Runtime = CLR (JIT + GC) that executes IL; BCL = the standard library types; SDK = compiler/CLI/build
   tooling; ASP.NET Core = a web framework *library* built on top of the runtime.
2. It auto-imports common namespaces project-wide, so those types resolve without explicit `using`
   directives. Trade-off: less obvious where a type originates.
3. Project references are a one-way, acyclic graph; since `Infrastructure → Core`, adding `Core → Infrastructure`
   would create a cycle the compiler rejects. It physically enforces "dependencies point inward," keeping the
   domain free of database concerns.
4. From **Azure Key Vault**, loaded into an in-memory `SecretService` at startup. The *bootstrap* credentials
   (TenantId/ClientId/ClientSecret + KV URL) come from plain `IConfiguration` (`builder.Configuration[...]`).
5. The singleton captures the first request's `DbContext` permanently (a "captive dependency"); since
   `DbContext` isn't thread-safe and accumulates tracked state, you get concurrency errors and stale/corrupt
   data.
6. Phase A: **register services** into the DI container (`builder.Services.Add...`). Phase B: **build the
   middleware pipeline and map endpoints** (`app.Use.../app.Map...`), then `app.Run()`.
</details>

---

[PROMPTS-FOR-OTHER-AGENTS.md](PROMPTS-FOR-OTHER-AGENTS.md)).


---

<a id="part-03"></a>

# Part 03 — Advanced C#: Generics, LINQ, async/await, Delegates, Nullable

> Goal: master the four language features that make this codebase tick — generics, delegates/LINQ,
> `async`/`await`, and nullable reference types — and learn to spot the real performance and correctness
> traps they hide in `CashTrax.Recon`.

---

Part 01 gave you the language; Part 02 gave you the platform. This part covers the features that separate
"I can read C#" from "I can read *this* C#." Everything below is grounded in files you've already met —
[Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs),
[IRepository.cs](../../CashTrax.Recon/CashTrax.Recon.Core/IRepositories/Base/IRepository.cs),
[Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs), and
[Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) — plus a few new ones. Some of these
sections end by pointing at a genuine bug or anti-pattern in the repo; learning to see those is the point.

---

<a id="p03-3-1-generics-write-the-code-once-use-it-for-every-type"></a>

## 3.1 Generics: write the code once, use it for every type

A **generic** type or method is parameterized by *another type*. Instead of writing one repository for
`Activity`, another for `AdjustmentLedger`, and so on, you write **one** repository that works for *any*
entity. The whole data-access layer of this project rests on a single generic class. From
[Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs):

```csharp
public class Repository<T> : IRepository<T> where T : class
{
    private readonly CashTraxContext _cashTraxContext;

    public Repository(CashTraxContext cashTraxContext) => _cashTraxContext = cashTraxContext;

    public virtual async Task<T> AddAsync(T entity)
    {
        await _cashTraxContext.Set<T>().AddAsync(entity);   // Set<T>() = "the table for T"
        await _cashTraxContext.SaveChangesAsync();
        return entity;
    }
}
```

- **`<T>`** is a **type parameter** — a placeholder filled in when the type is *used*. `Repository<Activity>`
  is one concrete type; `Repository<AdjustmentLedger>` is another. The compiler stamps out a specialized
  version for each `T`, so everything stays **type-safe** with **no casting** and no boxing.
- **`where T : class`** is a **generic constraint**: "`T` must be a reference type." EF Core's `DbSet<T>` /
  `Set<T>()` require a reference type (entities are classes), and the constraint also lets the code treat a
  missing row as `null`. Other constraints exist (`where T : new()`, `where T : BaseEntity`,
  `where T : struct`), but `class` is the one this repo uses.

The matching contract is the generic **interface** in
[IRepository.cs](../../CashTrax.Recon/CashTrax.Recon.Core/IRepositories/Base/IRepository.cs):

```csharp
public interface IRepository<T> where T : class
{
    Task<IReadOnlyList<T>> GetAllAsync();
    Task<T> GetByIdAsync(int id);
    Task<T> AddAsync(T entity);
    // ...
}
```

**Why generics here?** Without them you'd copy-paste `GetByIdAsync` into dozens of near-identical
repositories. With them, one tested implementation serves every entity, and the compiler still guarantees
that `Repository<Activity>.AddAsync` only accepts an `Activity`. That is the payoff: **reuse without losing
type safety**.

### Generic *methods* (a method can have its own `<T>`)

A method can also be generic, independent of its class. This repo has two:

```csharp
Task<int> DeleteByIdsAsync<T>(IEnumerable<long> ids) where T : class;
Task<List<T>> UpdateRangeAsyncs<T>(List<T> entities) where T : class;
```

A generic method lets the *caller* choose the type at the call site: `repo.DeleteByIdsAsync<Activity>(ids)`.
Inside `DeleteByIdsAsync`, `typeof(T)` is used reflectively to find the entity's primary key:

```csharp
public async Task<int> DeleteByIdsAsync<T>(IEnumerable<long> ids) where T : class
{
    var set = _cashTraxContext.Set<T>();
    var entityType = _cashTraxContext.Model.FindEntityType(typeof(T))!;
    var keyProp = entityType.FindPrimaryKey()!.Properties.Single();
    // ... build stub entities, RemoveRange, SaveChanges ...
}
```

### ⚠️ The shadowed type parameter (a real wart in this repo)

Look again at those two method signatures. The **class** is already `Repository<T>` — it has a `T`. But
`DeleteByIdsAsync<T>` and `UpdateRangeAsyncs<T>` each declare *their own* `<T>` that **shadows** the class's
`T`. The compiler even warns about it:

> **CS0693:** Type parameter `'T'` has the same name as the type parameter from outer type `'Repository<T>'`.

The two `T`s are completely unrelated. Inside `Repository<Activity>`, calling
`this.DeleteByIdsAsync<AdjustmentLedger>(ids)` is perfectly legal and deletes `AdjustmentLedger` rows — the
method ignores the repository's own entity type entirely. That is confusing and almost certainly not the
intent. The clean fix is to **drop the method-level `<T>`** and reuse the class parameter:

```csharp
// ✅ uses the repository's own T — no shadowing, no CS0693
Task<int> DeleteByIdsAsync(IEnumerable<long> ids);
Task<List<T>> UpdateRangeAsync(List<T> entities);
```

…or, if a *standalone* generic delete really is wanted, move it to a static/extension helper that isn't
already inside a generic class. Either way, two type parameters named `T` in the same scope is a smell.
(More on this design in Part 05 and Part 06.)

---

<a id="p03-3-2-delegates-and-lambdas-and-the-func-vs-expression-trap"></a>

## 3.2 Delegates and lambdas — and the `Func` vs `Expression<Func>` trap

A **delegate** is a type whose values are *methods* — a "function you can store in a variable and pass
around." The built-in generic delegates you'll see constantly:

| Delegate | Means | Example |
|---|---|---|
| `Action` | takes nothing, returns nothing | `Action onDone` |
| `Action<T>` | takes a `T`, returns nothing | `Action<string> log` |
| `Func<TResult>` | takes nothing, returns `TResult` | `Func<int> next` |
| `Func<T, bool>` | takes a `T`, returns `bool` (a **predicate**) | `condition` in `GetQueryableList` |
| `Func<T, object>` | takes a `T`, returns `object` (a **selector**) | navigation-property pickers |

A **lambda** is the terse syntax for writing an inline method to feed a delegate: `x => x.Id == 3` reads
"given `x`, return whether `x.Id == 3`." You've already seen lambdas all over `Program.cs`:

```csharp
options.AddPolicy(name: cashtraxuiOrigins, policy => { policy.WithOrigins(origins)...; });
builder.Services.AddSingleton(sp => { ... return new ServiceBusClient(...); });
```

### The crucial distinction: `Func<...>` vs `Expression<Func<...>>`

This is the single most important idea in the section, because it hides a real performance bug in this repo.

- A **`Func<T,bool>`** is **compiled code** — a delegate you can *invoke*. It runs **in memory**, in this
  process. Nothing can inspect *what it does*; it's a black box that returns a `bool`.
- An **`Expression<Func<T,bool>>`** is a **data structure describing the code** — an *expression tree*. It is
  not run directly; it can be **inspected and translated**. EF Core walks that tree and turns
  `x => x.Status == "Open"` into a SQL `WHERE Status = 'Open'` clause that runs **in the database**.

The same lambda literal `x => x.Status == "Open"` can become *either*, depending on the parameter type the
compiler is targeting. That dual meaning is what makes the next bug so easy to write.

[IRepository.cs](../../CashTrax.Recon/CashTrax.Recon.Core/IRepositories/Base/IRepository.cs) uses **both**
in one signature:

```csharp
IQueryable<T> GetQueryableList(
    Func<T, bool> condition,                              // ⚠️ a delegate (runs in memory)
    params Expression<Func<T, object>>[] navigationProperties);   // ✅ expression trees (Include → SQL)
```

The `params Expression<Func<T, object>>[]` part is exactly right: each navigation selector is an expression
tree, and the implementation passes them to EF Core's `Include`, which understands trees:

```csharp
foreach (Expression<Func<T, object>> navigationProperty in navigationProperties)
    dbQuery = dbQuery.Include<T, object>(navigationProperty);   // translated, eager-loads in SQL
```

### ⚠️ Why `Func<T,bool> condition` is a performance bug

Now watch what the implementation does with `condition`
([Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs)):

```csharp
IQueryable<T> dbQuery = _cashTraxContext.Set<T>();
// ...
list = dbQuery
    .AsNoTracking()
    .Where(condition)          // condition is a Func<T,bool>, NOT an Expression
    .AsQueryable<T>();
```

`dbQuery` is an `IQueryable<T>`, so you'd hope `.Where(...)` becomes a SQL `WHERE`. It does **not**. There are
two `Where` extension methods in play:

| Overload | Lives in | Takes | Runs |
|---|---|---|---|
| `Queryable.Where(IQueryable<T>, Expression<Func<T,bool>>)` | `System.Linq.Queryable` | an **expression tree** | translated to **SQL** |
| `Enumerable.Where(IEnumerable<T>, Func<T,bool>)` | `System.Linq.Enumerable` | a **delegate** | **in memory** |

Because `condition` is a `Func<T,bool>` *variable* (only a lambda **literal** can be implicitly converted to
an `Expression<Func<...>>`), the compiler can only bind to **`Enumerable.Where`**. So EF Core translates the
query *up to that point* — `SELECT * FROM <table>` with **no filter** — pulls **every row** of the table into
memory, and *then* filters client-side. On a reconciliation table with millions of rows that is catastrophic.
The trailing `.AsQueryable<T>()` re-wraps the in-memory result but the full table scan has already happened.

**The fix** is to change one type so the filter becomes part of the SQL:

```csharp
// ✅ now .Where(condition) binds to Queryable.Where and translates to a SQL WHERE clause
IQueryable<T> GetQueryableList(
    Expression<Func<T, bool>> condition,
    params Expression<Func<T, object>>[] navigationProperties);
```

Rule of thumb you must internalize for EF Core: **filters/projections that should run in the database must be
`Expression<Func<...>>`, never `Func<...>`.** Part 05 returns to this as *client-vs-server evaluation*.

---

<a id="p03-3-3-events-delegates-with-a-subscription-model-brief"></a>

## 3.3 Events: delegates with a subscription model (brief)

An **event** is a delegate field that callers may only `+=` (subscribe) / `-=` (unsubscribe) — the publisher
controls when it fires. You won't find a `public event` declaration in this codebase, but you *will* see the
**event/callback pattern** in the JWT pipeline. In
[Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs), `JwtBearerEvents` is a bag of callback
delegates the framework invokes at specific moments:

```csharp
options.Events = new JwtBearerEvents
{
    // fired when a request arrives, BEFORE the token is read
    OnMessageReceived = context =>
    {
        var accessToken = context.Request.Query["access_token"];
        var path = context.HttpContext.Request.Path;
        if (!string.IsNullOrEmpty(accessToken) && path.StartsWithSegments("/client"))
            context.Token = accessToken;          // teach SignalR/WebSocket to read the token from the query
        return Task.CompletedTask;                // a "do-nothing-async" completed Task
    },

    // fired after the token's signature is verified
    OnTokenValidated = context =>
    {
        var claims = context.Principal.Claims;
        var scope = claims.FirstOrDefault(c => c.Type == "scp")?.Value;
        if (scope == null || !scope.Contains("user_impersonation"))
            context.Fail("Missing required scope: user_impersonation");
        return Task.CompletedTask;
    }
};
```

Each assignment hands the framework a `Func<Context, Task>` to call back at the right lifecycle point — the
same "you give me a function, I'll invoke it when something happens" idea events formalize. Note
`Task.CompletedTask`: a synchronous handler that satisfies the `Task`-returning delegate without doing async
work. (The auth meaning of these handlers is Part 08; here they're just delegates-as-callbacks.)

---

<a id="p03-3-4-linq-one-query-language-for-collections-and-databases"></a>

## 3.4 LINQ: one query language for collections *and* databases

**LINQ** (Language-Integrated Query) is a set of standard operators — `Where`, `Select`, `FirstOrDefault`,
`Any`, `Single`, `Distinct`, … — usable over anything implementing `IEnumerable<T>` (in-memory) or
`IQueryable<T>` (translated to a backend like SQL). This repo uses LINQ everywhere. Real examples:

| Operator | What it does | Real use |
|---|---|---|
| `Where` | keep elements matching a predicate | `dbQuery.Where(condition)` (Repository) |
| `Select` | project each element into something new | `secretNames.Select(async name => …)` (Program) |
| `FirstOrDefault` | first match, or `null`/default if none | `Statuses.FirstOrDefault(x => x.Description.ToLower() == status.ToLower())` (Repository) |
| `Single` | the one and only element — **throws** if 0 or 2+ | `entityType.FindPrimaryKey()!.Properties.Single()` (Repository) |
| `Distinct` | remove duplicates | `ids?.Distinct()` (Repository `DeleteByIdsAsync`) |
| `Any` | "does at least one exist?" → `bool` | `entities?.Any() == true` (Repository `UpdateRangeAsyncs`) |

### Method syntax vs query syntax

Everything in this repo uses **method (fluent) syntax** — chained calls with lambdas:

```csharp
var s = _cashTraxContext.Statuses
    .FirstOrDefault(x => x.Description.ToLower() == status.ToLower());
```

C# also offers **query syntax**, which the compiler rewrites into the exact same method calls:

```csharp
var s = (from x in _cashTraxContext.Statuses
         where x.Description.ToLower() == status.ToLower()
         select x).FirstOrDefault();
```

They are equivalent; the repo simply prefers the fluent form. (Tip: `.ToLower()` on both sides forces a
case-insensitive compare *in SQL* here, but it can defeat an index — a `WHERE` with `COLLATE` or
`EF.Functions.Like` is usually better. Part 05.)

### Deferred execution — the trap that makes LINQ both powerful and surprising

LINQ operators are **lazy**: they build a *description* of the query and do **nothing** until something
*enumerates* it (a `foreach`, `.ToList()`, `.ToListAsync()`, `.FirstOrDefault()`, `.Count()`, …). Two
consequences visible in this repo:

```csharp
// GetAllAsync: ToListAsync() FORCES execution right now — one SQL round-trip, results materialized.
public async Task<IReadOnlyList<T>> GetAllAsync()
    => await _cashTraxContext.Set<T>().AsNoTracking().ToListAsync();

// GetQueryableList: returns IQueryable<T> — DEFERRED. No SQL runs until the *caller* enumerates it.
public virtual IQueryable<T> GetQueryableList(Func<T,bool> condition, ...) { ... return list; }
```

Returning an unexecuted `IQueryable<T>` is deliberate — it lets the caller add more `Where`/`OrderBy`/paging
before the single SQL query fires. The danger is enumerating the same query twice (two round-trips) or
enumerating it after the `DbContext` is disposed (an exception). And as §3.2 showed, *what* gets pushed into
SQL depends on `Func` vs `Expression`.

### `AsNoTracking` interplay

`AsNoTracking()` (in both methods above) tells EF Core: "I'm only **reading** — don't put these entities in
the change tracker." That's faster and uses less memory, but the returned objects are detached, so you can't
just mutate one and call `SaveChanges`. Read paths use `AsNoTracking`; write paths don't. (Change tracking is
a Part 05 topic; recognize the call here.)

### `Select` that projects to **tasks** (a LINQ + async combo)

[Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) fans out Key Vault reads with `Select`:

```csharp
var secretTasks = secretNames.Select(async name =>
{
    KeyVaultSecret secret = await secretClient.GetSecretAsync(name);
    secretService.SetSecret(name, secret.Value);
});                         // secretTasks is IEnumerable<Task> — and, being LINQ, not started yet
await Task.WhenAll(secretTasks);   // enumerating here starts every task; we await them all together
```

The lambda is `async`, so `Select` projects each name to a `Task`, giving `IEnumerable<Task>`. Because
`Select` is deferred, the tasks don't actually start until `Task.WhenAll` materializes the sequence — then
they all run concurrently. This is the parallel-startup technique Part 01 previewed, expressed entirely in
LINQ + `async`.

---

<a id="p03-3-5-async-await-deeply"></a>

## 3.5 `async`/`await`, deeply

Almost every I/O method here — database, Service Bus, SignalR, blob storage, Key Vault — is asynchronous.
You met the syntax in Part 01; now the machinery.

### The mental model: `await` is a state machine, not a blocked thread

When the compiler sees `await someTask` inside an `async` method, it **rewrites the method into a state
machine**. Conceptually:

1. The method runs normally until the first `await` on an operation that **isn't finished yet**.
2. At that point the method **returns** to its caller, handing back a `Task` that represents "the rest of
   this method, still to come." **The thread is released** back to the thread pool to do other work — it is
   *not* parked waiting.
3. When the awaited operation completes, the runtime schedules a **continuation**: the method resumes right
   after the `await`, with all its local variables intact.

So `await` means "suspend here and free the thread; resume when the result is ready" — **not** "block this
thread until done." That's why one web server can juggle thousands of in-flight requests on a small thread
pool (Part 09 ties this to scalability).

### `Task` vs `Task<T>` vs `void`

| Return type | Meaning | Use |
|---|---|---|
| `Task` | async work, **no** result | `DeleteAsync`, `PublishAsync`, `SendAsync` |
| `Task<T>` | async work that **produces a `T`** | `AddAsync` → `Task<T>`, `GetByIdAsync` → `Task<T>` |
| `void` (`async void`) | **fire-and-forget; avoid** | only for top-level event handlers |

`async void` is dangerous: it can't be awaited, and an exception inside it can crash the process because no
one is there to observe it. This repo correctly avoids it — note the JWT handlers in §3.3 return
`Task.CompletedTask` rather than being `async void`. The only "void" async-ish thing here is the
*sync-over-async* wrapper in `Publisher` (next), and that's a plain `void`, not `async void`.

### `CancellationToken` — cooperative cancellation

[Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs) threads a token all the
way to the network call:

```csharp
public Task PublishAsync(string queueName, ParamsToPublish message,
    CancellationToken cancellationToken = default)              // default == CancellationToken.None
    => SendAsync(queueName, message, cancellationToken);

private async Task SendAsync<T>(string queueName, T message, CancellationToken cancellationToken)
{
    // ...
    await sender.SendMessageAsync(serviceBusMessage, cancellationToken);   // honors cancellation
}
```

A `CancellationToken` is how a caller says "stop early" (request aborted, shutdown, timeout). It's
*cooperative*: the token doesn't kill anything; the awaited method checks it and bails out cleanly. `= default`
makes it optional, defaulting to `CancellationToken.None` ("never cancels"). Passing the token down to
`SendMessageAsync` is the right pattern — don't swallow it.

### `await using` and `IAsyncDisposable`

```csharp
await using var sender = _serviceBusClient.CreateSender(queueName);
await sender.SendMessageAsync(serviceBusMessage, cancellationToken);
```

`ServiceBusSender` holds an AMQP link that must be torn down with an async network call, so it implements
**`IAsyncDisposable`**. `await using` calls `DisposeAsync()` when the variable leaves scope — the async
counterpart of the ordinary `using` (which calls the synchronous `Dispose()` of `IDisposable`). Compare with
the **synchronous** `using` declaration in
[AiDataService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/AiDataService.cs):

```csharp
using var ms = new MemoryStream();   // MemoryStream is IDisposable → sync Dispose() at end of scope
```

Both are **`using` declarations** (no braces): the object is disposed at the end of the enclosing block,
even if an exception is thrown.

### `ConfigureAwait` (and why this repo omits it)

By default, after an `await`, the continuation resumes on the captured **SynchronizationContext** if one
exists. Legacy ASP.NET and UI frameworks have one (the UI/request thread); **ASP.NET Core does not**. In
library code you often write `await task.ConfigureAwait(false)` to *not* capture a context (a small perf win
and a deadlock-avoidance habit). This repo uses `ConfigureAwait` **nowhere** — which is acceptable for an
ASP.NET Core app because there's no SynchronizationContext to capture. If any of this code were extracted into
a reusable library, adding `.ConfigureAwait(false)` would be the correct hygiene.

### ⚠️ Sync-over-async: the `GetAwaiter().GetResult()` anti-pattern (real, in this repo)

[Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs) exposes synchronous
wrappers over its async methods:

```csharp
public void Publish(string queueName, ParamsToPublish message)
    => PublishAsync(queueName, message).GetAwaiter().GetResult();   // ⚠️ blocks a thread on async work
```

`.GetAwaiter().GetResult()` **blocks the calling thread** until the async operation finishes. Why it's risky:

- **Thread-pool starvation.** The calling thread sits idle holding a slot while the I/O runs. Do this on many
  requests at once and the pool runs dry, throttling the whole server — the exact opposite of what `async`
  buys you.
- **Deadlock (context-dependent).** In an environment *with* a SynchronizationContext (classic ASP.NET, WPF,
  WinForms), the continuation needs the very thread you've blocked → permanent deadlock. ASP.NET Core has no
  such context, so a hard deadlock is unlikely *here* — but the starvation problem remains.
- Why `.GetAwaiter().GetResult()` and not `.Result`/`.Wait()`? All three block; the first **unwraps the real
  exception**, whereas `.Result`/`.Wait()` wrap it in an `AggregateException`. So if you must block, this is
  the least-bad form — but the goal is to *not block*.

**When is it barely acceptable?** A console app's top-level code before C# 7.1 `async Main`, or bridging to a
third-party **synchronous** interface you genuinely cannot change. Neither applies here: the fix is to delete
the sync wrappers and have callers `await PublishAsync(...)` — `async` should flow "all the way up."

---

<a id="p03-3-6-nullable-reference-types-because-enable"></a>

## 3.6 Nullable reference types (because `<Nullable>enable</Nullable>`)

Part 02 noted the Api `.csproj` sets `<Nullable>enable</Nullable>`
([CashTrax.Recon.Api.csproj](../../CashTrax.Recon/CashTrax.Recon.Api/CashTrax.Recon.Api.csproj)). With this
on, the compiler distinguishes:

- **`string`** — a reference the compiler believes is **never null**. Assigning `null` to it warns.
- **`string?`** — a reference that **may be null**. The compiler forces you to null-check before dereferencing.

This is **compile-time** analysis only (no runtime change); its job is to kill `NullReferenceException`s
before they ship. The record in
[CtinCallbackPayload.cs](../../CashTrax.Recon/CashTrax.Recon.Core/DTOs/CtinCallbackPayload.cs) models exactly
which fields can be absent:

```csharp
public sealed record CtinCallbackEntry(
    long ID,
    string? ISIN,        // may be null — instruments aren't all ISIN-identified
    string? SEDOL,
    string? CUSIP,
    string? Description
);
```

`ID` is a non-nullable `long`; the identifier strings are `string?` because a given security may lack any one
of them. The types now *document* the data's shape and force callers to handle the `null` cases.

### The `!` null-forgiving operator

Sometimes you know more than the compiler. The **null-forgiving operator** `!` says "trust me, this isn't
null here," suppressing the warning. `DeleteByIdsAsync` in
[Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs) uses it
four times:

```csharp
var entityType = _cashTraxContext.Model.FindEntityType(typeof(T))!;   // FindEntityType returns IEntityType?
var keyProp    = entityType.FindPrimaryKey()!.Properties.Single();    // FindPrimaryKey returns IKey?
var stub       = Activator.CreateInstance<T>()!;
typeof(T).GetProperty(keyName)!.SetValue(stub, id);                   // GetProperty returns PropertyInfo?
```

Each API legitimately *can* return null (an unmapped type, a keyless entity, a missing property), but for a
real EF-mapped entity they won't — so `!` silences the warning. ⚠️ **The cost:** `!` disables the safety net.
If your assumption is wrong, you get the very `NullReferenceException` nullable was meant to prevent. Use it
only when you're certain, ideally with a comment explaining *why* it can't be null.

### `?.` and `??` recap (from Part 01)

Nullable RT pairs naturally with the null operators you already know:

```csharp
var stubs = ids?.Distinct().Select(...).ToList() ?? new List<T>();    // Repository: null ids → empty list
var scope = claims.FirstOrDefault(c => c.Type == "scp")?.Value;       // Program: null match → null scope
```

`?.` short-circuits to `null` if the left side is null; `??` supplies a fallback when the left side *is*
null. Together they let you write null-safe one-liners instead of nested `if`s.

---

<a id="p03-3-7-other-modern-c-you-ll-meet-in-this-repo"></a>

## 3.7 Other modern C# you'll meet in this repo

A grab-bag of features that show up constantly. Each is real code from the project.

### Records (immutable data carriers)

A **`record`** is a class (or struct) the compiler enriches with **value equality**, a readable `ToString()`,
`init`-only positional properties, deconstruction, and `with`-expression copying. They're ideal for
**immutable DTOs**. From
[DataSheetColumnDataType.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Helpers/DataSheetColumnDataType.cs):

```csharp
public record DataTypeChoice(string Value, string Label, string Group);   // 3 init-only props + equality
```

Two `DataTypeChoice` values are **equal when their fields are equal** (unlike a normal class, which compares
by reference). Contrast with the *mutable* DTO
[ParamsToPublish.cs](../../CashTrax.Recon/CashTrax.Recon.Core/DTOs/ParamsToPublish.cs), a plain class with
`{ get; set; }` properties and reference equality — the right choice when an object is meant to be filled in
and mutated. Rule of thumb: **`record` for immutable values, `class` for mutable entities/services.**

### Collection expressions and target-typed `new` (C# 12+)

The same file builds its list with a **collection expression** `[ ... ]` and **target-typed `new(...)`**:

```csharp
public static IReadOnlyList<DataTypeChoice> All { get; } =
[
    new("int8",  "int8 - 8-bit signed integer", "integer"),   // type inferred from the list's element type
    new("bool",  "bool - Boolean (True or False)", "boolean"),
    // ...
];
```

`[...]` is the modern initializer that works for arrays, `List<T>`, and more; `new("int8", …)` omits the type
name because the compiler infers `DataTypeChoice` from context.

### Tuples (lightweight multi-value returns)

A **tuple** bundles several values without declaring a class. `UploadInputFileAsync` in
[AiDataService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/AiDataService.cs) returns two values with
**named** tuple elements:

```csharp
private async Task<(string BlobPath, long Size)> UploadInputFileAsync(IFormFile file)
{
    // ...
    return (blobName, file.Length);       // a tuple literal
}

// caller — tuple DECONSTRUCTION into two locals:
var (blobPath, size) = await UploadInputFileAsync(uploadFile);
```

`Task<(string BlobPath, long Size)>` says "asynchronously returns a path *and* a size" without inventing a
`UploadResult` class. Tuples also appear as collection element types elsewhere, e.g.
`new Dictionary<(string TableName, long SourceId), CustodianCurrencyAmountDTO>()` in `TurboMatchService`.
Use tuples for *internal*, short-lived groupings; use a named DTO/record for anything that crosses a public
API boundary (a tuple's element names aren't as self-documenting in serialization).

### Pattern matching

**Pattern matching** tests an object's shape/type and optionally binds it. Part 01 showed the type-pattern
`switch` in
[ExceptionHandlingMiddleware.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Middleware/ExceptionHandlingMiddleware.cs):

```csharp
switch (ex)
{
    case UnauthorizedAccessException _:           // "if ex IS an UnauthorizedAccessException"
        statusCode = (int)HttpStatusCode.Forbidden;
        break;
}
```

Modern C# also offers the **`switch` expression**, which returns a value instead of mutating one — the same
logic, denser:

```csharp
var statusCode = ex switch
{
    UnauthorizedAccessException => (int)HttpStatusCode.Forbidden,
    ArgumentException           => (int)HttpStatusCode.BadRequest,
    _                           => (int)HttpStatusCode.InternalServerError,   // _ = default
};
```

### Object/collection initializers & string interpolation (recap)

Both pervade the code. Object initializers set properties right after construction; string interpolation
(`$"..."`) embeds values — and supports **format specifiers**:

```csharp
var serviceBusMessage = new ServiceBusMessage(body)        // object initializer
{
    ContentType = "application/json",
    MessageId   = Guid.NewGuid().ToString()
};

var origins = new[] { "http://localhost:8080", "http://localhost:8081" };   // collection initializer
storageFileName: $"Recon/Recon{DateTime.UtcNow:yyyy-MM-dd}.log"             // interpolation + format
var blobName    = $"{Guid.NewGuid():N}_{safeName}";                          // :N formats the Guid
```

`{DateTime.UtcNow:yyyy-MM-dd}` and `{Guid.NewGuid():N}` show the `{value:format}` form — the part after the
colon controls rendering.

---

<a id="p03-3-8-common-pitfalls-consolidated"></a>

## 3.8 Common pitfalls (consolidated)

The traps from this part, in one place — several are live in this repo today:

1. **`Func<T,bool>` where `Expression<Func<T,bool>>` was needed** (`GetQueryableList`). The filter runs in
   memory after loading the **entire table** instead of becoming a SQL `WHERE`. Fix: use the expression type.
   (§3.2)
2. **Shadowed generic type parameter** (`DeleteByIdsAsync<T>` / `UpdateRangeAsyncs<T>` inside `Repository<T>`).
   Triggers compiler warning **CS0693** and lets a `Repository<A>` operate on entity `B`. Fix: reuse the class
   `T`. (§3.1)
3. **Sync-over-async** (`Publish(...) => PublishAsync(...).GetAwaiter().GetResult();`). Blocks a thread-pool
   thread; deadlock-prone where a SynchronizationContext exists. Fix: make it async all the way up. (§3.5)
4. **`async void`** anywhere but an event handler — exceptions escape unobserved and can crash the app. The
   repo avoids it; keep it that way. (§3.5)
5. **Overusing `!` (null-forgiving).** It silences the compiler but reintroduces the `NullReferenceException`
   risk if your assumption is wrong. Only where genuinely guaranteed non-null. (§3.6)
6. **Enumerating a deferred `IQueryable<T>` twice, or after the `DbContext` is disposed.** Two SQL round-trips,
   or an `ObjectDisposedException`. Materialize once with `ToListAsync()` when you're done composing. (§3.4)
7. **Dropped `CancellationToken`.** Accepting a token and not passing it to the inner async call silently
   defeats cancellation. `Publisher` does it right — follow that. (§3.5)

---

<a id="p03-3-9-check-yourself"></a>

## 3.9 Check yourself

1. What is the difference between `Func<T,bool>` and `Expression<Func<T,bool>>`, and why does it turn
   `GetQueryableList` into a performance bug?
2. Why does the compiler warn (CS0693) on `DeleteByIdsAsync<T>` inside `Repository<T>`, and what does the
   method-level `T` actually refer to?
3. Explain, in thread terms, what `await sender.SendMessageAsync(...)` does that
   `PublishAsync(...).GetAwaiter().GetResult()` does **not**.
4. Why is `.GetAwaiter().GetResult()` preferred over `.Result` when you're (reluctantly) forced to block on a
   task?
5. In `GetAllAsync`, what does `AsNoTracking()` change, and why is it appropriate there but not on a write path?
6. The Key Vault loader does `secretNames.Select(async name => …)` then `await Task.WhenAll(secretTasks)`.
   Given LINQ's deferred execution, *when* do the secret fetches actually start?
7. What does the `!` in `entityType.FindPrimaryKey()!.Properties.Single()` tell the compiler, and what's the
   risk if you're wrong?
8. When would you return a tuple like `(string BlobPath, long Size)` versus defining a `record`/DTO?

<details><summary>Answers</summary>

1. `Func<T,bool>` is compiled, in-memory code (a black box that runs in this process); `Expression<Func<T,bool>>`
   is a data tree describing the code that EF Core can translate to SQL. Because `condition` is typed `Func`,
   `.Where(condition)` binds to `Enumerable.Where`, so EF loads the **whole table** into memory and filters
   client-side instead of emitting a SQL `WHERE`. Fix: type it `Expression<Func<T,bool>>`.
2. The class already declares `T` (`Repository<T>`); the method redeclares its own `<T>`, shadowing it —
   CS0693. The method's `T` is whatever the *caller* specifies at the call site and is **unrelated** to the
   repository's entity type, so a `Repository<A>` could delete `B` rows.
3. `await` releases the calling thread back to the pool while the network send is in flight and resumes via a
   continuation when it completes — no thread is blocked. `.GetAwaiter().GetResult()` **blocks** the calling
   thread for the entire duration, holding a pool slot idle (risking starvation, and deadlock where a
   SynchronizationContext exists).
4. All three (`.Result`, `.Wait()`, `.GetAwaiter().GetResult()`) block, but `.Result`/`.Wait()` wrap any
   exception in an `AggregateException`; `.GetAwaiter().GetResult()` rethrows the **original** exception
   unwrapped, giving cleaner error handling.
5. `AsNoTracking()` tells EF not to add the returned entities to the change tracker — faster, less memory, but
   the entities are detached so you can't mutate-then-`SaveChanges`. Perfect for a read-only `GetAllAsync`;
   wrong for a write path, which needs tracking to persist changes.
6. Not until `Task.WhenAll` enumerates the sequence. `Select` is lazy, so projecting the names to `Task`s
   doesn't run the async lambdas; materializing the `IEnumerable<Task>` (which `WhenAll` does) invokes each
   lambda and starts all the fetches near-simultaneously.
7. `!` is the null-forgiving operator: "I assert this isn't null here," suppressing the nullable warning since
   `FindPrimaryKey()` returns `IKey?`. If the assertion is wrong (e.g. a keyless entity), you get a
   `NullReferenceException` at runtime — exactly what nullable analysis was meant to prevent.
8. Use a tuple for an **internal, short-lived** grouping of a few values (cheap, no new type). Use a
   `record`/DTO when the shape crosses a public/API boundary or is serialized, where named, self-documenting
   members and stable equality matter.
</details>

---


---

<a id="part-04"></a>

# Part 04 — ASP.NET Core Web API: Hosting, Middleware, Controllers, Routing, DI

> Goal: understand how an HTTP request actually becomes a C# method call and a JSON response in this API —
> the host, the middleware pipeline, controllers and routing, model binding, and how Dependency Injection
> hands your controller everything it needs. Every concept is grounded in this project's real `Api` layer.

---

<a id="p04-4-1-the-30-second-mental-model"></a>

## 4.1 The 30-second mental model

**ASP.NET Core** is the web framework this project is built on. Its job is to turn a raw HTTP request
(bytes on a socket) into a call to one of *your* methods, and to turn the value that method returns back into
an HTTP response. Everything in this part is about the machinery between "bytes arrive" and "JSON leaves".

The whole `Api` project is small on purpose — it is the **composition root** plus a thin layer of HTTP
endpoints. Three kinds of files do almost all the work:

| File / folder | Role | Section |
|---|---|---|
| [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) | builds the host, registers services, assembles the pipeline | 4.2–4.5, 4.10 |
| [Controllers/](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/) | the HTTP endpoints (actions) | 4.6–4.9 |
| [ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs) | the DI registrations that wire the whole app together | 4.11–4.13 |

Part 02 already introduced the **Generic Host** and the two-phase `builder` → `app` shape; this part picks up
where that left off and goes deep on the request path.

---

<a id="p04-4-2-hosting-recap-and-the-request-lifecycle"></a>

## 4.2 Hosting recap and the request lifecycle

A quick recap from Part 02: [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) uses
**top-level statements** (no visible `Main`) and the **minimal hosting** model. There are two phases split by
`builder.Build()`:

```csharp
var builder = WebApplication.CreateBuilder(args);   // PHASE A — register services

builder.Services.AddDbContext<CashTraxContext>(...);
builder.Services.AddSignalR(...);
builder.Services.AddControllers().AddJsonOptions(...);
builder.Services.RegisterServices();                // our extension method
// ...

var app = builder.Build();                          // boundary

app.UseRouting();                                   // PHASE B — assemble the pipeline
app.UseCors(cashtraxuiOrigins);
app.UseAuthentication();
app.UseAuthorization();
app.MapControllers();

app.Run();                                          // start Kestrel; block until shutdown
```

**Kestrel** is the built-in cross-platform web server. `app.Run()` starts it listening and blocks the main
thread. From then on, every request flows through this sequence:

```
HTTP request
   │
   ▼
Kestrel  ──►  Middleware pipeline (in registration order)  ──►  Endpoint (your controller action)
   ▲                                                                      │
   │                                                                      ▼
HTTP response  ◄──  Middleware pipeline (in REVERSE order)  ◄──  ActionResult serialized to JSON
```

Two things to internalize from that diagram, both expanded below:

1. The **middleware pipeline** is an ordered chain; a request travels *down* it and the response travels back
   *up* it. Order is a correctness concern, not a style choice (§4.4).
2. The **endpoint** at the bottom is selected by **routing** and constructed by **Dependency Injection**
   (§4.6, §4.11).

---

<a id="p04-4-3-what-middleware-actually-is"></a>

## 4.3 What middleware actually is

A **middleware** is just a component that sits in the request pipeline and gets a chance to run code *before*
and *after* the rest of the pipeline. Each one holds a reference to "the next thing in the chain" — a
delegate called `RequestDelegate` — and decides whether (and when) to call it.

The cleanest example in this repo is the (currently disabled — see §4.5)
[ExceptionHandlingMiddleware.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Middleware/ExceptionHandlingMiddleware.cs):

```csharp
public class ExceptionMiddleware
{
    private readonly RequestDelegate _next;
    private readonly ILogger<ExceptionMiddleware> _logger;

    public ExceptionMiddleware(RequestDelegate next, ILogger<ExceptionMiddleware> logger)
    {
        _next = next;          // "the rest of the pipeline" is injected in
        _logger = logger;
    }

    public async Task InvokeAsync(HttpContext context)
    {
        try
        {
            await _next(context);              // run everything further down the chain
        }
        catch (Exception ex)
        {
            await HandleExceptionAsync(context, ex);   // ...and wrap any failure
        }
    }
}
```

Three things define the middleware contract:

- **`RequestDelegate _next`** — a delegate (`Task Invoke(HttpContext)`; see Part 03 on delegates) representing
  the next middleware. Calling `await _next(context)` passes control downstream. *Not* calling it
  **short-circuits** the pipeline (auth middleware does this when it rejects a request).
- **`HttpContext context`** — the per-request object holding the request, the response, the authenticated
  user, and a per-request DI scope. One `HttpContext` per request flows through every middleware.
- **`InvokeAsync(HttpContext)`** — the method the framework calls. Code *before* `await _next(...)` runs on
  the way down; code *after* it runs on the way back up.

This "wrap the next thing" shape is the **chain-of-responsibility** pattern, and it is why ordering matters so
much: each middleware wraps everything registered after it.

---

<a id="p04-4-4-why-pipeline-order-matters"></a>

## 4.4 Why pipeline order matters

In [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs), Phase B registers the middleware in this
exact order:

```csharp
app.UseSwagger();
app.UseSwaggerUI();

app.UseHttpsRedirection();

app.UseRouting();                       // 1. decide WHICH endpoint matches

app.UseCors(cashtraxuiOrigins);         // 2. apply cross-origin rules

app.UseAuthentication();                // 3. who is the caller? (build ClaimsPrincipal)
app.UseAuthorization();                 // 4. are they allowed to hit this endpoint?

app.UseWebSockets();                    // 5. enable WebSocket upgrades (for SignalR)

app.MapHub<NotificationHub>("/client"); // 6. SignalR hub endpoint (Part 07)

app.MapControllers();                   // 7. controller endpoints

app.Run();
```

The order encodes hard dependencies between stages:

| Stage | Must come before | Why |
|---|---|---|
| `UseRouting` | CORS, auth, endpoints | downstream stages need to know *which* endpoint matched (its metadata, e.g. `[Authorize]`) |
| `UseCors` | `UseAuthentication` | a browser's CORS **pre-flight** (`OPTIONS`) must be answered even for protected endpoints; if auth ran first it could reject the pre-flight |
| `UseAuthentication` | `UseAuthorization` | you must establish *who the user is* before you can check *what they're allowed to do* |
| `UseAuthorization` | `MapControllers`/`MapHub` | the `[Authorize]` decision must be made before the action runs |
| `UseWebSockets` | `MapHub` | the hub needs the WebSocket upgrade to be enabled first |

Get this wrong and you don't get a compile error — you get a *runtime* bug: CORS pre-flights failing, or
`[Authorize]` silently not enforced because authorization ran before routing knew the endpoint. (The auth and
CORS details live in **Part 08**; here the lesson is that the *sequence itself* is the configuration.)

> **A subtle modern nicety:** `UseAuthentication`/`UseAuthorization` work without an explicit `UseEndpoints`
> block because minimal hosting adds the endpoint middleware automatically at the end. `MapControllers` and
> `MapHub` register *which* endpoints exist; `UseRouting` is what *selects* one per request.

---

<a id="p04-4-5-the-disabled-exception-middleware-a-real-gap-in-this-codebase"></a>

## 4.5 The disabled exception middleware (a real gap in this codebase)

Here is a genuine issue worth dwelling on. The exception middleware from §4.3 exists, but look at how it is
"registered" in [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs):

```csharp
#region "custom logger"

//commented by arun: throwing exception

//app.UseMiddleware(typeof(ExceptionHandlingMiddleware));

#endregion

app.MapControllers();
```

It is **commented out**. Several things are wrong here, and recognizing them is the point:

1. **It does nothing.** Because the line is commented, there is no centralized exception handling middleware in
   the pipeline at all. Any exception that escapes a controller is handled by the framework's default
   developer/exception behavior, **not** by the project's `CT-500` / `CT-403` envelope.
2. **It wouldn't even compile if you naively uncommented it.** The commented line references
   `typeof(ExceptionHandlingMiddleware)` — but the class in
   [ExceptionHandlingMiddleware.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Middleware/ExceptionHandlingMiddleware.cs)
   is actually named **`ExceptionMiddleware`** (the *file* is `ExceptionHandlingMiddleware.cs`; the *type* is
   `ExceptionMiddleware`). The type `ExceptionHandlingMiddleware` does not exist.
3. **Namespace mismatch.** That class lives in namespace `CashTrax.Recon.Middleware` (not
   `CashTrax.Recon.Api.Middleware`), and `Program.cs` has no `using` for it — another reason the line as
   written can't work.

**Consequence today:** every controller compensates by wrapping its body in `try/catch … throw;` (see
[GroupBreaksController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/GroupBreaksController.cs) and
[ReconController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/ReconController.cs)). That scatters
error handling across dozens of actions instead of doing it once in middleware — and the handling is
inconsistent (some actions return `StatusCode(500, ...)`, some rethrow, some swallow). The correct fix is to
re-enable centralized handling with the right type name and `using`:

```csharp
app.UseMiddleware<ExceptionMiddleware>();   // strongly-typed overload; no typeof(), no string
```

…placed **early** in the pipeline (so it wraps everything downstream), typically right after `UseRouting`.
The broader "right exception strategy" is **Part 08**; the lesson *here* is mechanical: middleware only runs if
it is actually in the pipeline, and `UseMiddleware<T>()` is safer than `UseMiddleware(typeof(...))`.

---

<a id="p04-4-6-controllers-and-actions"></a>

## 4.6 Controllers and actions

A **controller** is a class that groups related HTTP endpoints; each public method decorated with an HTTP verb
attribute is an **action**. The simplest controller in the project,
[BreaksController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/BreaksController.cs), is the perfect
spine:

```csharp
[Authorize]
[Route("api/[controller]")]
[ApiController]
public class BreaksController : ControllerBase
{
    private readonly ILogger<BreaksController> _logger;
    private readonly IBreaksService _breaksService;

    public BreaksController(ILogger<BreaksController> logger, IBreaksService breaksService)
    {
        _logger = logger;
        _breaksService = breaksService;
    }

    [HttpGet("AllBreaks")]
    public async Task<ActionResult<ResponseModel<SmaBreakTransaction>>> GetBreaks([FromQuery] string model)
    {
        var models = JsonConvert.DeserializeObject<ServerModels>(model);
        var result = await _breaksService.GetBreaks(models);
        return result;
    }
}
```

Decode every piece:

| Element | Meaning |
|---|---|
| `: ControllerBase` | the base class for **API** controllers (no View support, unlike `Controller`). Gives you `Ok()`, `NotFound()`, `BadRequest()`, `File()`, `StatusCode()`, `User`, etc. |
| `[ApiController]` | opts into API conventions: automatic `400` on model-validation failure, inference of binding sources (`[FromBody]` for complex types), and `ProblemDetails` error shapes |
| `[Route("api/[controller]")]` | the **route template**; `[controller]` is a token replaced by the class name minus "Controller" → `api/Breaks` (§4.7) |
| `[Authorize]` | every action requires an authenticated caller (enforced by `UseAuthorization`); see Part 08 |
| `[HttpGet("AllBreaks")]` | this action answers `GET api/Breaks/AllBreaks` |
| `async Task<ActionResult<…>>` | async action (Part 03) returning either an HTTP result *or* the payload type |
| constructor parameters | **constructor injection** — the framework supplies `ILogger<>` and `IBreaksService` (§4.11) |

Notice what `BreaksController` does **not** do: no `try/catch`, no manual status codes. It binds input,
delegates to a **service** (`IBreaksService`), and returns. That thinness is the goal — the controller is an
*adapter* between HTTP and the business layer (Part 06). Compare with
[GroupBreaksController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/GroupBreaksController.cs), where
every action is wrapped in:

```csharp
catch (Exception ex)
{
    _logger.LogError("Error Occured in GetAllGroups: ", ex);   // ⚠️ see pitfall below
    throw;
}
```

The bare `throw;` is correct (it preserves the stack trace, unlike the `throw ex;` anti-pattern from Part 01),
but the *logging call itself* is subtly wrong — covered in §4.14.

### `ActionResult<T>` vs returning `T` directly

`ActionResult<ResponseModel<T>>` lets an action return **either** an HTTP result helper (`Ok(...)`,
`NotFound(...)`) **or** the bare payload, which the framework then wraps in a `200 OK`. `BreaksController`
returns the bare `result`; [ReconController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/ReconController.cs)
mixes both — e.g. `GetReconDetail` returns `NotFound($"Recon with ID {reconId} not found")` for a miss and
`Ok(res)` otherwise:

```csharp
[HttpGet("GetReconDetail")]
public async Task<ActionResult<ReconDetailDTO>> GetReconDetail([FromQuery] int reconId)
{
    var res = await _reconService.GetReconDetail(reconId);
    if (res == null)
        return NotFound($"Recon with ID {reconId} not found");
    return Ok(res);
}
```

That is the idiomatic shape: distinct HTTP status codes for distinct outcomes. Many other actions in this repo
instead return the raw type (`Task<List<...>>`, `Task<ResponseModel<...>>`) and therefore can only ever
produce `200` or an unhandled `500` — a consistency gap noted in §4.14.

---

<a id="p04-4-7-the-responsemodel-envelope-convention"></a>

## 4.7 The `ResponseModel<T>` envelope convention

Most "list" endpoints return a `ResponseModel<T>` rather than a bare list. It is defined in
[ServerModels.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Helpers/ServerModels.cs):

```csharp
public class ResponseModel<T>
{
    public int TotalCount { get; set; }
    public int PageCount { get; set; }
    public int Page { get; set; }
    public int PageSize { get; set; }

    public int? ModuleID { get; set; }
    public List<GroupByOptionDto> group_by_options { get; set; } = new();
    public object returnData { get; set; }
    //public List<T> returnData { get; set; }
}
```

This is a **response envelope**: instead of returning just the rows, the API returns the rows *plus* paging
metadata (`TotalCount`, `Page`, `PageSize`) and grouping options in one consistent shape. The UI grid needs
the total count to render a pager, so wrapping every list result this way is a sensible cross-cutting
convention. `CustomGroupResponseModel<T> : ResponseModel<T>` extends it with a `MaxMatchId` for the
grouping/match screens (inheritance, Part 01).

> **A teaching-worthy wart:** look at the commented-out line. `returnData` is typed `object`, not `List<T>`.
> That means the generic parameter `T` on `ResponseModel<T>` is currently **decorative** — it documents intent
> (`ResponseModel<BreakTransactionDTO>` *reads* as "a page of break DTOs") but the compiler enforces nothing
> about what `returnData` actually holds. A consumer must cast. The strongly-typed version (`List<T> returnData`)
> was started and abandoned. This is exactly the kind of "read code critically" detail Part 01 promised:
> the type signature promises more than the implementation delivers.

---

<a id="p04-4-8-routing-attribute-routing-and-templates"></a>

## 4.8 Routing: attribute routing and templates

**Routing** maps an incoming URL+verb to exactly one action. This project uses **attribute routing** — the
route lives in attributes on the controller and its methods (the alternative, convention-based
`MapControllerRoute`, is not used here).

The pattern is always: a controller-level `[Route]` template plus an action-level verb attribute, concatenated.

```csharp
[Route("api/[controller]")]     // controller template
public class BreaksController : ControllerBase
{
    [HttpGet("AllBreaks")]      // action template
    public async Task<...> GetBreaks(...) { ... }   //  ->  GET  api/Breaks/AllBreaks

    [HttpGet("GetCashBreaks")]  //  ->  GET  api/Breaks/GetCashBreaks
}
```

Key ideas:

- **`[controller]` token** — replaced at startup with the controller's name minus the `Controller` suffix.
  `BreaksController` → `Breaks`, so the base path is `api/Breaks`. Rename the class and the route follows
  automatically.
- **Verb attributes carry the sub-path** — `[HttpGet("AllBreaks")]`, `[HttpPost("SaveOrUpdateBreakGroupTransactions")]`,
  `[HttpPut("ToggleCTINActiveStatus")]`, `[HttpDelete]`. The string is appended to the controller template.
- **Route parameters** bind into action parameters by name. From `ReconController`:

  ```csharp
  [HttpGet("{Id}")]
  public async Task<ActionResult<ReconPlanResponseDTO>> Get(int Id) => ...   //  GET api/Recon/123

  [HttpGet("GetAIReconById/{id}")]
  public async Task<ActionResult<AIReconDTO>> GetAIReconById(int id) => ...  //  GET api/Recon/GetAIReconById/5
  ```

  The `{Id}` segment is captured from the URL and bound to the `Id` parameter.
- **Verb + template uniqueness** — two `GET` actions can't share the same final template. Note `ReconController`
  has two methods named `Get` (an overload taking `string model` at `api/Recon`, and one taking `int Id` at
  `api/Recon/{Id}`); they coexist because their *templates* differ, not because of C# overloading.

This API leans on **RPC-style** names (`GetCashBreaks`, `SaveOrUpdateBreakGroupTransactions`) rather than
strict REST resources. That's a legitimate, common choice for an internal line-of-business API; it trades REST
purity for explicit, self-documenting endpoint names.

---

<a id="p04-4-9-model-binding-and-the-json-blob-in-a-query-string-pattern"></a>

## 4.9 Model binding (and the JSON-blob-in-a-query-string pattern)

**Model binding** is how the framework fills your action's parameters from the request. The binding *source* is
chosen by attributes (or inferred, thanks to `[ApiController]`):

| Attribute | Reads from | Example in repo |
|---|---|---|
| `[FromQuery]` | the URL query string | `GetBreaks([FromQuery] string model)` |
| `[FromBody]` | the request body (JSON) | `Add([FromBody] ReconDTO createReconPlan)` |
| `[FromRoute]` | a route template segment | `Get(int Id)` bound from `{Id}` |
| (none, complex type) | inferred as `[FromBody]` under `[ApiController]` | `GenerateFilebyInterfaceTask(ExportTaskRequest …)` |
| (none, simple type) | inferred as `[FromQuery]` | `GetTransactionsByTypeAsync(int? Transactiontype, bool isGrouped)` |

The signature pattern that dominates the read-side of this API is unusual and worth understanding:

```csharp
[HttpGet("AllBreaks")]
public async Task<ActionResult<ResponseModel<SmaBreakTransaction>>> GetBreaks([FromQuery] string model)
{
    var models = JsonConvert.DeserializeObject<ServerModels>(model);   // parse a JSON BLOB from the query string
    var result = await _breaksService.GetBreaks(models);
    return result;
}
```

Instead of binding individual query parameters, the action takes **one `string model`** that is itself a
**JSON document**, then hand-parses it with Newtonsoft's `JsonConvert.DeserializeObject<ServerModels>` into the
rich [`ServerModels`](../../CashTrax.Recon/CashTrax.Recon.Core/Helpers/ServerModels.cs) envelope:

```csharp
public class ServerModels
{
    public List<FilterModel> Filters { get; set; }   // column filters
    public PaginationModel Pagination { get; set; }  // page number + size
    public List<SortingModel> Sort { get; set; }     // sort columns + direction
    public string Search { get; set; }               // free-text search
    public string? group_by_options { get; set; }
}
```

So a request looks like `GET /api/Breaks/AllBreaks?model={"filters":[…],"pagination":{…},"sort":[…]}`
(URL-encoded). **Why do this?** The UI is a data grid that sends arbitrary, deeply-nested filter/sort/paging
state; cramming it into one JSON parameter avoids declaring dozens of query parameters and matches what the
grid component already produces.

**The trade-offs** (this is a real design tension in the codebase):

| JSON-blob-in-query-string (current) | Idiomatic typed binding (`[FromQuery] ServerModels model`) |
|---|---|
| One opaque `string`; arbitrary nesting "just works" | Framework binds nested properties for you — no manual parse |
| **No automatic model validation** — you parse by hand | `[ApiController]` validates and returns `400` automatically |
| Swagger shows a meaningless `string model` field | Swagger documents each real field |
| Uses **Newtonsoft** to parse, but responses serialize with **System.Text.Json** (two serializers, two rule sets — see §4.13 and Part 02) | One serializer, consistent rules |
| A malformed blob throws inside your code | Binding failures are handled before your code runs |

A more idiomatic version would be `GetBreaks([FromBody] ServerModels model)` on a `POST` (bodies are the right
place for complex objects), or a typed `[FromQuery]` bind. The blob approach isn't *wrong* — it's a pragmatic
fit for a grid UI — but you pay for it in lost validation and dual-serializer complexity. `ReconController`'s
`GetDailyFundBalances` shows the cost vividly: it parses the same `model` string by hand with `JObject`/`JArray`
and a pile of `TryParseExact`/`BadRequest` guards that typed binding would have done for free.

> **Heads-up on the two serializers:** the *inbound* `model` blob is parsed by **Newtonsoft**
> (`JsonConvert.DeserializeObject`), while the *outbound* `ResponseModel<T>` is serialized by
> **System.Text.Json** (configured via `AddJsonOptions`, §4.13). They have different attribute models and
> casing rules. When a property serializes oddly, the first question is always "*which* serializer is in play
> on this side of the call?"

---

<a id="p04-4-10-dependency-injection-from-the-consumer-side"></a>

## 4.10 Dependency Injection from the consumer side

Part 02 introduced the DI **container** and the three lifetimes from the *registration* side. This section is
the *consumer* side: how a controller actually gets its dependencies.

When a request routes to `BreaksController.GetBreaks`, the framework must first **construct a
`BreaksController`**. It looks at the constructor:

```csharp
public BreaksController(ILogger<BreaksController> logger, IBreaksService breaksService)
```

…and resolves each parameter from the container, **recursively**: to build `IBreaksService` it builds
`BreaksService`, which needs `IBreaksRepository` → `BreaksRepository` → `CashTraxContext`, and so on. The
controller writes none of that wiring — it just declares what it needs as constructor parameters and stores
them in `readonly` fields. That is **constructor injection**, and it's why the controller depends on the
*interface* `IBreaksService` (swappable, testable) rather than the concrete class.

Every one of those resolutions is configured in
[ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs) and
[Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs). The registration is a map from
"interface someone asks for" → "concrete class to build" + "how long to keep it":

```csharp
services.AddTransient<IBreaksService, BreaksService>();        // ServiceCollectionExtension.cs
services.AddTransient<IBreaksRepository, BreaksRepository>();
builder.Services.AddScoped<IPublisher, Publisher>();           // Program.cs
builder.Services.AddSingleton(secretService);
```

### The three lifetimes, with this project's real registrations

| Lifetime | One instance per… | Real examples in this repo |
|---|---|---|
| **Singleton** | the whole app | `SecretService`, `ServiceBusClient`, `WebSocketManager`, the `Channel<…>` queues (all in Program.cs / ServiceCollectionExtension.cs) |
| **Scoped** | one HTTP request | `IReconNotificationHubService`, `IPublisher`, `HttpClientService`, `IAIPayloadBuilder`, `ICtinCallbackService`, and `CashTraxContext` (scoped by default via `AddDbContext`) |
| **Transient** | every injection | the bulk of the `I…Service`/`I…Repository` pairs (`IReconService`, `IRuleService`, `IBreaksRepository`, …) |

The mechanical rules to remember:

- **Resolving a scope.** Each request gets its own DI **scope**, hung off `HttpContext`. "Scoped" means "one
  instance per request scope"; the same `CashTraxContext` is shared by every object resolved within that one
  request, then disposed when the request ends.
- **Transient from a scope is fine.** A transient `BreaksRepository` resolved during a request receives that
  request's scoped `CashTraxContext` and is discarded after use — correct and cheap.
- **The dangerous direction is singleton → scoped.** A singleton outlives every request, so if it captures a
  scoped dependency it holds the *first* request's instance forever. See §4.12.

> **A non-idiomatic registration to notice:** `services.AddTransient<IHttpContextAccessor, HttpContextAccessor>();`.
> The standard call is `services.AddHttpContextAccessor()`, which registers it as a **singleton** (its state
> lives in a static `AsyncLocal`, so singleton is correct and cheaper). Registering it transient isn't broken
> here, but it's unusual — worth flagging when you read the file.

---

<a id="p04-4-11-typed-httpclient-and-the-captive-dependency-trap"></a>

## 4.11 Typed `HttpClient` and the captive-dependency trap

One registration is special:

```csharp
services.AddHttpClient<IJobServiceClient, JobServiceClient>();
```

This is a **typed client** registration. Rather than `new`-ing an `HttpClient` (which, if done naively per
call, exhausts sockets) or registering one as a plain transient, `AddHttpClient` hands `JobServiceClient` an
`HttpClient` backed by a pooled, rotated `HttpMessageHandler` managed by `IHttpClientFactory`. It is the
correct way to consume HTTP APIs in .NET. Note the cluster of commented-out lines around it
(`//services.AddTransient<IJobServiceClient, JobServiceClient>();`, plus the whole `IJobService`/`IJobRepository`
family) — the "Job" subsystem is largely disabled, and only the typed `HttpClient` survives.

### The captive-dependency trap

`CashTraxContext` is registered **scoped** and is **not thread-safe**. The classic bug:

```csharp
// ❌ DON'T: inject a scoped DbContext into a singleton
services.AddSingleton<SomeCache>();   // SomeCache's ctor takes CashTraxContext
```

The singleton is built once, captures the *first* request's `CashTraxContext`, and reuses it for every
subsequent request on every thread. Because `DbContext` isn't thread-safe and accumulates tracked entities,
you get intermittent concurrency exceptions and stale/corrupt reads under load. This is the **captive
dependency** problem (Part 02 named it; Part 09 revisits it under scaling).

This repo's singletons are deliberately chosen to be safe to share: `ServiceBusClient` and `HttpClient` are
designed to be long-lived and thread-safe, `WebSocketManager` and the `Channel<…>` queues are concurrency
primitives, and `SecretService` is effectively read-only after startup. None of them capture a `DbContext`.
Keeping it that way is a maintenance rule, not an accident.

> By default the container does **not** stop you from making this mistake. ASP.NET Core's *scope-validation*
> can catch some cases at startup in Development, but the discipline is yours: don't inject anything shorter-lived
> than the holder into a singleton.

---

<a id="p04-4-12-the-disabled-hosted-services-background-work"></a>

## 4.12 The disabled hosted services (background work)

[ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs) contains
a large block of commented-out registrations:

```csharp
// services.AddHostedService<AINotesActionService>();
// services.AddHostedService<AIMatchActionService>();
// services.AddHostedService<StartActionService>();
// services.AddHostedService<ReconManagerService>();
// ...
services.AddSingleton(Channel.CreateUnbounded<WebSocketRequestType>());
services.AddSingleton(Channel.CreateUnbounded<AIMatchWorkflowModelResponse>());
services.AddSingleton(Channel.CreateUnbounded<ReconWorkflowModel>());
```

An **`IHostedService`** is a long-running background worker started by the Generic Host when the app boots and
stopped on shutdown — used here for the reconciliation/AI-match workflow pipeline. The `Channel<T>` singletons
are the in-process queues those workers read from (producer/consumer). **Right now the workers are disabled**
(commented out) but the channels are still registered — so anything that *writes* to a channel currently has no
background consumer draining it. This matters when you reason about behavior: registering the plumbing doesn't
run the workflow. The full treatment of hosted services, channels, and the Service Bus pub/sub they coordinate
with is **Part 07**; the point *here* is simply that these are DI registrations like any other, and commented
ones don't run.

---

<a id="p04-4-13-swagger-json-options-and-automapper-the-rest-of-phase-a"></a>

## 4.13 Swagger, JSON options, and AutoMapper (the rest of Phase A)

A few more Phase-A registrations round out the host. Each gets a fuller treatment elsewhere; know what they do.

**Swagger / OpenAPI** — auto-generated, interactive API documentation:

```csharp
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen();
// ...later, in Phase B:
app.UseSwagger();      // serves the OpenAPI JSON document
app.UseSwaggerUI();    // serves the interactive HTML explorer
```

`AddEndpointsApiExplorer` discovers your endpoints; `AddSwaggerGen` builds the OpenAPI spec from your routes,
parameters, and `[ProducesResponseType]` attributes; `UseSwagger`/`UseSwaggerUI` serve the doc and the test UI.
(Note these are enabled unconditionally — the `if (app.Environment.IsDevelopment())` guard around them is
commented out, so Swagger is exposed in every environment, a Part-08 hardening consideration.)

**JSON options** — the serializer used for controller *responses*:

```csharp
builder.Services.AddControllers()
    .AddJsonOptions(options =>
    {
        options.JsonSerializerOptions.Converters.Add(new UtcDateTimeConverter());
    });
```

`AddControllers()` registers the MVC services that make controllers work; `AddJsonOptions` customizes the
**System.Text.Json** serializer the framework uses to turn your returned objects into the response body. The
`UtcDateTimeConverter` forces `DateTime` values to serialize as UTC — important in a reconciliation system
spanning time zones. Remember (§4.9): this configures the **outbound** serializer only; the inbound `model`
blobs are parsed separately by **Newtonsoft**. Two serializers coexist (Part 02, Part 06).

**AutoMapper** — convention-based object-to-object mapping (entities ↔ DTOs):

```csharp
builder.Services.AddAutoMapper(cfg =>
{
    cfg.ShouldMapProperty = p => p.GetMethod != null && (p.GetMethod.IsPublic || p.GetMethod.IsAssembly);
}, AppDomain.CurrentDomain.GetAssemblies());
```

This scans loaded assemblies for mapping `Profile`s and registers an `IMapper`. The DTO/Mapper layer is the
subject of **Part 06**; here just note it's one more service the container provides to your services.

---

<a id="p04-4-14-common-pitfalls-several-live-in-this-codebase"></a>

## 4.14 Common pitfalls (several live in this codebase)

1. **Disabled exception middleware (§4.5).** `app.UseMiddleware(typeof(ExceptionHandlingMiddleware));` is
   commented out *and* names a type that doesn't exist (the class is `ExceptionMiddleware`, in namespace
   `CashTrax.Recon.Middleware`). There is currently **no** centralized error handling; controllers compensate
   with scattered, inconsistent `try/catch`. Fix: `app.UseMiddleware<ExceptionMiddleware>();` placed early.

2. **A controller whose `catch` itself crashes.** In
   [ExportController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/ExportController.cs) the field
   `_logger` is declared but **never assigned** — the constructor only takes `IExportService`:

   ```csharp
   readonly ILogger<ExportController> _logger;       // never set
   public ExportController(IExportService exportService)
   {
       _exportService = exportService;               // _logger stays null
   }
   // ...
   catch (Exception ex)
   {
       _logger.LogError("Error Occured in …: ", ex); // 💥 NullReferenceException
       throw;
   }
   ```

   If the action throws, the catch block throws a `NullReferenceException` on `_logger`, **masking the real
   error**. Fix: add `ILogger<ExportController> logger` to the constructor and assign it (constructor injection
   done right, §4.10).

3. **The JSON-blob-in-query-string binding (§4.9).** `[FromQuery] string model` then
   `JsonConvert.DeserializeObject<ServerModels>(model)` bypasses model binding and validation, hides the real
   shape from Swagger, and drags in a second JSON serializer. Prefer typed binding or `[FromBody]` on a `POST`.

4. **Logging the exception as a message argument, not as an exception.**
   `_logger.LogError("Error Occured in GetAllGroups: ", ex);` calls the `LogError(string message, params object[] args)`
   overload, so `ex` is treated as a (never-used) format argument — you lose the structured exception/stack
   trace. The correct overload is exception-first: `_logger.LogError(ex, "Error in GetAllGroups");`
   ([ReconController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/ReconController.cs)'s
   `GetReconAsOfDates` already does it the right way — contrast the two).

5. **DI lifetime mistakes / captive dependencies (§4.11).** Injecting a scoped `CashTraxContext` (or anything
   scoped) into a singleton captures the first request's instance forever, causing thread-safety and
   stale-data bugs. Keep singletons free of scoped dependencies.

6. **Inconsistent return contracts (§4.6).** Some actions return `ActionResult<T>` (can express `404`/`400`),
   others return raw `T`/`ResponseModel<T>` (only `200` or an unhandled `500`). Pick one convention per API so
   clients get predictable status codes.

---

<a id="p04-4-15-check-yourself"></a>

## 4.15 Check yourself

1. In the middleware pipeline, what does `await _next(context)` do, and what happens if a middleware *doesn't*
   call it?
2. Why must `UseAuthentication` come before `UseAuthorization`, and why must both come after `UseRouting`?
3. The exception middleware exists but never runs. Give the *two* separate reasons the commented line in
   `Program.cs` wouldn't work even if you uncommented it.
4. What does `[controller]` resolve to for `BreaksController`, and what is the full route of its
   `[HttpGet("AllBreaks")]` action?
5. Explain the `[FromQuery] string model` + `JsonConvert.DeserializeObject<ServerModels>(model)` pattern. Name
   two concrete downsides versus typed model binding.
6. When a request hits `BreaksController.GetBreaks`, who constructs the controller, and how does it obtain an
   `IBreaksService`?
7. Why is injecting the scoped `CashTraxContext` into a singleton a bug, and which of this project's singletons
   are safe to share instead?

<details><summary>Answers</summary>

1. It invokes the rest of the pipeline (the next middleware, ultimately the endpoint). Code before it runs on
   the way down, code after it on the way back up. Not calling it **short-circuits** the pipeline — the
   downstream middleware and the endpoint never run (e.g. an auth middleware rejecting a request).
2. Authentication establishes *who* the caller is (builds the `ClaimsPrincipal`); authorization decides *what*
   they may do — you need identity before you can check permissions. Both come after `UseRouting` because the
   authorization decision depends on the matched endpoint's metadata (e.g. its `[Authorize]` attribute).
3. (a) The line is commented out, so it's not in the pipeline at all. (b) Even uncommented, it references
   `typeof(ExceptionHandlingMiddleware)` — a type that doesn't exist; the class is named `ExceptionMiddleware`
   (and lives in `CashTrax.Recon.Middleware`, which isn't `using`-imported). Use
   `app.UseMiddleware<ExceptionMiddleware>();`.
4. `[controller]` → `Breaks` (class name minus the `Controller` suffix). The controller template `api/[controller]`
   becomes `api/Breaks`, and the action appends `AllBreaks`, giving `GET api/Breaks/AllBreaks`.
5. The action takes one query parameter that is itself a JSON document; the code hand-parses it (with
   Newtonsoft) into the `ServerModels` filter/sort/paging envelope. Downsides: no automatic model validation
   (you parse and guard by hand), Swagger only shows a useless `string model`, and it introduces a second JSON
   serializer (Newtonsoft inbound vs System.Text.Json outbound).
6. The framework/DI container constructs it, resolving each constructor parameter recursively. It builds
   `IBreaksService` from the registration `AddTransient<IBreaksService, BreaksService>()`, then builds
   `BreaksService`'s own dependencies (`IBreaksRepository` → `BreaksRepository` → `CashTraxContext`) the same way.
7. A singleton is created once and lives for the whole app; capturing the scoped `CashTraxContext` pins the
   first request's instance forever. `DbContext` isn't thread-safe and accumulates tracked state, so this
   produces concurrency errors and stale/corrupt data. Safe-to-share singletons here include `ServiceBusClient`,
   the typed `HttpClient`, `WebSocketManager`, the `Channel<…>` queues, and `SecretService` — all thread-safe
   or effectively read-only.
</details>

---

[PROMPTS-FOR-OTHER-AGENTS.md](PROMPTS-FOR-OTHER-AGENTS.md)).


---

<a id="part-05"></a>

# Part 05 — Entity Framework Core & Data Access

> Goal: understand how this project talks to its SQL Server database — what an ORM is, how the
> `CashTraxContext` and its `DbSet<T>`s map C# objects to tables, how change tracking and `SaveChanges`
> work, and how the generic `Repository<T>` wraps it all. We ground every idea in the real (and
> sometimes flawed) data-access code of `CashTrax.Recon`.

---

<a id="p05-5-1-what-an-orm-is-and-why-it-exists"></a>

## 5.1 What an ORM is, and why it exists

A relational database stores **rows in tables**; your program works with **objects** (instances of C#
classes). Bridging the two by hand means writing SQL strings, opening connections, reading result sets
column-by-column, and copying values into objects — tedious and error-prone. An **ORM
(Object-Relational Mapper)** automates that bridge: you declare classes that mirror tables, and the ORM
generates the SQL, runs it, and **materializes** rows into objects (and back).

**Entity Framework Core (EF Core)** is Microsoft's ORM, and it is this project's entire data layer. It
lives in the `Infrastructure` project (the only layer that should know SQL exists — see Part 06). The
package references that make it work are in
[CashTrax.Recon.Infrastructure.csproj](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/CashTrax.Recon.Infrastructure.csproj):

```xml
<PackageReference Include="Microsoft.EntityFrameworkCore" Version="10.0.5" />
<PackageReference Include="Microsoft.EntityFrameworkCore.Relational" Version="10.0.5" />
<PackageReference Include="Microsoft.EntityFrameworkCore.SqlServer" Version="10.0.5" />  <!-- the SQL Server provider -->
<PackageReference Include="Microsoft.EntityFrameworkCore.Tools" Version="10.0.5">         <!-- design-time CLI tooling -->
  <PrivateAssets>all</PrivateAssets>
</PackageReference>
<PackageReference Include="Microsoft.Data.SqlClient" Version="7.0.0" />                    <!-- the raw ADO.NET driver -->
```

The **`SqlServer`** package is the *provider* — the piece that knows how to translate EF Core's
operations into the T-SQL dialect SQL Server understands. (There are other providers for PostgreSQL,
SQLite, etc.; swapping the provider is most of what it takes to change databases.) `Microsoft.Data.SqlClient`
is the low-level ADO.NET driver underneath, used directly when the repo runs raw SQL (§5.8).

> **What an ORM is *not*:** it is not magic, and it does not hide the database. Misusing it produces slow
> queries, surprise round-trips, and subtle correctness bugs — several of which exist in this very repo.
> A big part of this part is learning to *see through* the abstraction.

---

<a id="p05-5-2-the-dbcontext-your-session-with-the-database"></a>

## 5.2 The `DbContext`: your session with the database

The center of EF Core is the **`DbContext`** — one object that represents a single **session/connection**
to the database. This project's is `CashTraxContext`, split across two files (a `partial class`, see
Part 01):

- [CashTraxContext.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Data/CashTraxContext.cs) — the
  **scaffolded** file: ~270 `DbSet<T>` properties and a 1500-line `OnModelCreating` describing every
  table relationship. This file is tool-generated (§5.10) — you don't hand-edit it.
- [CashTraxContextPartial.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Data/CashTraxContextPartial.cs)
  — the **hand-written** half, holding query configuration and extra `DbSet`s for stored procedures/views.

```csharp
public partial class CashTraxContext : DbContext
{
    public CashTraxContext() { }
    public CashTraxContext(DbContextOptions<CashTraxContext> options) : base(options) { }

    public virtual DbSet<Activity> Activities { get; set; }
    public virtual DbSet<AdjustmentLedger> AdjustmentLedgers { get; set; }
    public virtual DbSet<Balance> Balances { get; set; }
    public virtual DbSet<SmaBreak> SmaBreaks { get; set; }
    // ... ~260 more ...
}
```

Two things to internalize:

1. **The `DbContext` is a Unit of Work.** It tracks every change you make to the objects it loaded, and
   then `SaveChanges()` writes them all in **one transaction** (§5.5). "Unit of Work" is the design
   pattern name for "batch up changes, commit them together."
2. **It is registered *scoped* (one per HTTP request)** via `AddDbContext<CashTraxContext>(...)` in
   `Program.cs` (Part 04). This matters enormously: a `DbContext` is **not thread-safe**, and accumulates
   tracked state. Injecting it into a **singleton** captures the first request's context forever — the
   "captive dependency" bug from Part 02. One request → one context → disposed at request end.

### `DbSet<T>` is a table; `Set<T>()` is the generic door

Each `DbSet<T>` property *is* a table you can query and write. `db.Balances` ≈ `SELECT ... FROM Recon.Balances`.
But the generic `Repository<T>` (§5.7) doesn't know which property it needs at compile time, so it uses
the **`Set<T>()`** method — "give me the `DbSet` for whatever `T` is" — seen all over
[Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs):

```csharp
await _cashTraxContext.Set<T>().AddAsync(entity);
return await _cashTraxContext.Set<T>().AsNoTracking().ToListAsync();
```

`Set<Balance>()` and the `Balances` property return the same thing; `Set<T>()` is just the version you can
call when `T` is a type parameter.

---

<a id="p05-5-3-entities-mapping-from-c-property-to-sql-column"></a>

## 5.3 Entities & mapping: from C# property to SQL column

An **entity** is a plain C# class (a "POCO") that EF Core maps to a table. This repo uses two mapping
mechanisms *together*:

### (a) Data Annotations — attributes on the entity

Look at [Activity.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/Activity.cs):

```csharp
[Table("Activities", Schema = "Fileinterface")]   // table name + schema
public partial class Activity
{
    [Key]                                          // this is the primary key
    public int ID { get; set; }

    [Column("Activity")]                            // C# property "Activity1" maps to column "Activity"
    [StringLength(250)]                             // nvarchar(250) / varchar(250)
    [Unicode(false)]                                // varchar, not nvarchar
    public string Activity1 { get; set; } = null!;

    public string? Description { get; set; }        // nullable column

    [Column(TypeName = "datetime")]
    public DateTime? ActivityDate { get; set; }
}
```

Each property becomes a **column**; its C# type and attributes decide the SQL type and nullability. Note
how `string?` ↔ nullable column and `string ... = null!` ↔ `NOT NULL` (the `null!` placates the nullable
compiler, Part 03). Money columns are explicit: in
[AdjustmentLedger.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/AdjustmentLedger.cs) and
[Balance.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/Balance.cs),

```csharp
[Column(TypeName = "money")]
public decimal Amount { get; set; }          // decimal, never double — the "money rule" from Part 01
```

### (b) Fluent API — configuration in `OnModelCreating`

The same model is *also* configured fluently in
[CashTraxContext.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Data/CashTraxContext.cs):

```csharp
modelBuilder.Entity<Balance>(entity =>
{
    entity.HasKey(e => e.ID).HasName("PK__Balances__3214EC27AB37A89F");

    entity.HasOne(d => d.Currency).WithMany(p => p.Balances)   // FK relationship
        .OnDelete(DeleteBehavior.ClientSetNull)
        .HasConstraintName("FK_ReconBalances_Currencies");
});
```

Fluent config expresses things attributes can't (composite keys, delete behavior, named constraints,
default value SQL). For example a **composite key**:

```csharp
modelBuilder.Entity<MatchObjectRuleset>(entity =>
    entity.HasKey(e => new { e.MatchObjectID, e.RulesetID }));   // two columns form the PK
```

and a **DB-generated default**:

```csharp
entity.Property(e => e.CreatedDate).HasDefaultValueSql("(getdate())");
```

> **When the two conflict, Fluent wins.** Fluent API is configured later (in `OnModelCreating`) and
> overrides data annotations. This repo keeps them consistent because both were generated from the same
> database (§5.10), but you should know the precedence.

### Primary keys, and a fragile assumption

Every entity here has a key. Most are named **`ID`** and are `int`:

```csharp
[Key] public int ID { get; set; }            // Activity, Balance, SmaBreak, ...
```

…but **not all**. [AdjustmentLedger.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/AdjustmentLedger.cs)
uses a **`long`** key (`public long ID { get; set; }`), and `Notification` is keyed **`Id`** (lowercase
`d`): `entity.HasKey(e => e.Id)` in `OnModelCreating`. This inconsistency is the root of a real bug in the
repository — covered in §5.7 and §5.11. The lesson: **don't assume the key is an `int` named exactly
`"ID"`.** EF Core itself never assumes that; it discovers the key from the model
(`entityType.FindPrimaryKey()`), and so should your generic code.

### Navigation properties & eager loading (`Include`)

A foreign key in the database becomes a **navigation property** in C# — a reference to the related
*object*, not just its id. `AdjustmentLedger` carries both:

```csharp
public int CurrencyID { get; set; }                              // the raw FK value (a column)

[ForeignKey("CurrencyID")]
[InverseProperty("AdjustmentLedgers")]
public virtual Currency Currency { get; set; } = null!;          // the navigation (NOT a column)
```

`CurrencyID` is stored; `Currency` is *navigated to*. The `virtual` keyword lets EF Core build a proxy for
lazy loading, and `[InverseProperty]` names the matching collection on the other side
(`Currency.AdjustmentLedgers`).

By default the related object is **not** loaded — `adj.Currency` would be `null`. To pull it in the same
query you **eager-load** with `Include`. The generic repo does this generically in `GetQueryableList`:

```csharp
foreach (Expression<Func<T, object>> navigationProperty in navigationProperties)
    dbQuery = dbQuery.Include<T, object>(navigationProperty);     // SQL JOIN per navigation
```

so a caller writes `GetQueryableList(cond, x => x.StatusNavigation, x => x.CreatedByNavigation)` to JOIN in
two related tables (real call in §5.6). For deeper graphs, `ThenInclude` chains further —
[BreaksRepository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/BreaksRepository.cs)
uses it:

```csharp
_cashTraxContext.Currencies
    .Include(c => c.AccountCurrencyDecimals)
        .ThenInclude(acd => acd.CustodianAccount)
            .ThenInclude(ca => ca.CustodianAccountLegalEntities)
```

> **A note on `BaseEntity`.** [BaseEntity.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/BaseEntity.cs)
> defines the audit columns (`CreatedBy`, `CreatedDate`, `UpdatedBy?`, `UpdatedDate?`). You might expect
> every entity to inherit it — but in this repo the **scaffolded entities do *not*** (they declare audit
> columns inline, e.g. `AdjustmentLedger.CreatedBy`). `BaseEntity` is actually inherited by **DTOs**
> (`ReconDTO`, `RuleSetResponseDto`, `RuleResponseDto`). Worth knowing so you don't go looking for a base
> class that isn't on the entities. (DTOs vs entities: Part 06.)

---

<a id="p05-5-4-change-tracking-the-heart-of-ef-core"></a>

## 5.4 Change tracking (the heart of EF Core)

When you load an entity *with tracking*, the `DbContext` keeps a snapshot of it in its **change tracker**.
Mutate a property, and at `SaveChanges` time EF Core diffs the snapshot and emits exactly the `UPDATE`
needed. Each tracked entity has an **`EntityState`**: `Added`, `Unchanged`, `Modified`, `Deleted`, or
`Detached` (not tracked at all).

### This project tracks *nothing* by default

Critically, [CashTraxContextPartial.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Data/CashTraxContextPartial.cs)
sets a **global no-tracking policy**:

```csharp
protected override void OnConfiguring(DbContextOptionsBuilder optionsBuilder)
{
    optionsBuilder.EnableSensitiveDataLogging(false);
    optionsBuilder.UseQueryTrackingBehavior(QueryTrackingBehavior.NoTracking);   // ← every query is no-tracking
}
```

This has two big consequences:

1. **The many `AsNoTracking()` calls in the repo are redundant** — e.g. in `GetAllAsync` and
   `GetQueryableList`. They're harmless, but they re-state the global default. (They're also self-documenting,
   which is arguably their value.)
2. **Updates must be made explicit.** Since query results are detached, EF Core isn't watching them, so a
   plain "load, change a property, SaveChanges" does *nothing*. The code must call `Update()` (or set state)
   to tell EF Core "this entity is modified." That's why `UpdateAsync` exists at all.

### Tracked vs `AsNoTracking()` — why read-only queries skip tracking

| | Tracked | `AsNoTracking()` |
|---|---|---|
| Snapshots kept | yes (memory + CPU) | no |
| Detects your edits for `SaveChanges` | yes | no |
| Best for | read-modify-write | read-only display/reporting |
| Identity resolution (same row → same object) | yes | no |

For read-only queries — the vast majority of this reporting-heavy app — tracking is pure overhead: it costs
memory and risks **accidental writes** (you tweak a value for display and an unexpected `UPDATE` slips out
at the next `SaveChanges`). Defaulting to no-tracking is a defensible, performance-minded choice for a
read-heavy API.

### The manual "detach dance" in `UpdateAsync`

Because the context isn't tracking, `UpdateAsync` in
[Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs) does a
guard against a *different* problem — two objects with the same key being tracked at once (which throws):

```csharp
public async Task<T> UpdateAsync(T entity)
{
    var existingEntity = _cashTraxContext.Set<T>().Local       // already-tracked instances
        .FirstOrDefault(e => _cashTraxContext.Entry(e).Property("ID").CurrentValue.Equals(
            _cashTraxContext.Entry(entity).Property("ID").CurrentValue));

    if (existingEntity != null)
        _cashTraxContext.Entry(existingEntity).State = EntityState.Detached;   // evict the old one

    _cashTraxContext.Set<T>().Update(entity);     // mark the incoming entity Modified
    await _cashTraxContext.SaveChangesAsync();
    return entity;
}
```

`Local` is the set of entities the context is *currently* tracking. `Entry(e)` gives the tracking entry,
through which you can read state and per-property values. The code finds any tracked entity with the same
`"ID"`, **detaches** it, then `Update()`s the new one. `Update()` sets the whole entity to `Modified`
(every column is written, not just the changed ones).

⚠️ **The hardcoded `"ID"` string is the fragility from §5.3.** `Entry(entity).Property("ID")` throws for
any entity whose key isn't literally named `ID` — e.g. `Notification` (keyed `Id`). The robust way is what
`DeleteByIdsAsync` does: ask the model for the real key name (§5.7).

### The bigger hammer: `ChangeTracker.Clear()`

`UpdateRangeAsyncs<T>` sidesteps the duplicate-tracking problem entirely:

```csharp
public async Task<List<T>> UpdateRangeAsyncs<T>(List<T> entities) where T : class
{
    if (entities?.Any() == true)
    {
        _cashTraxContext.ChangeTracker.Clear();   // detach EVERYTHING the context is tracking
        _cashTraxContext.UpdateRange(entities);
        await _cashTraxContext.SaveChangesAsync();
    }
    return entities;
}
```

`ChangeTracker.Clear()` wipes the tracker clean so there can be no key collision before `UpdateRange`. It's
blunt but effective for a bulk update where you don't care about other in-flight tracked state. Contrast it
with the older `UpdateRangeAsync` (no trailing *s*) in the same file, which is **buggy**: it calls
`Set<List<T>>()` (there is no entity type `List<T>`, so this throws at runtime) and `SaveChangesAsync()`
*inside* a `foreach` (one round-trip per row). Treat that method as a cautionary example, not a model.

---

<a id="p05-5-5-savechanges-and-the-implicit-transaction"></a>

## 5.5 `SaveChanges` and the implicit transaction

Nothing is written until you call **`SaveChanges()` / `SaveChangesAsync()`**. At that moment EF Core:

1. inspects the change tracker for `Added` / `Modified` / `Deleted` entities,
2. generates the `INSERT` / `UPDATE` / `DELETE` statements,
3. wraps them in **one implicit transaction**, and
4. commits — so it's all-or-nothing.

```csharp
public virtual async Task<T> AddAsync(T entity)
{
    await _cashTraxContext.Set<T>().AddAsync(entity);   // stages: state = Added (no SQL yet)
    await _cashTraxContext.SaveChangesAsync();           // emits INSERT, in a transaction
    return entity;                                        // entity.ID now populated by the DB
}
```

Two implications:

- **Batch related writes into one `SaveChanges`** so they share a transaction and either all succeed or all
  roll back. Calling `SaveChanges` per row (as the buggy `UpdateRangeAsync` does) gives you N transactions
  and no atomicity.
- After an `INSERT`, the DB-generated key flows back into the object — `entity.ID` is filled in
  automatically.

Use the **`Async`** versions everywhere a request thread would otherwise block on I/O (Part 03 explains
why this keeps the server scalable; Part 09 connects it to throughput).

---

<a id="p05-5-6-iqueryable-vs-ienumerable-the-most-important-idea-in-this-part"></a>

## 5.6 `IQueryable<T>` vs `IEnumerable<T>` — the most important idea in this part

This is the distinction that separates a fast data layer from a slow one, and this repo gets it **wrong** in
an instructive way.

| | `IEnumerable<T>` | `IQueryable<T>` |
|---|---|---|
| Lives in | **memory** (LINQ-to-Objects) | a **query tree** (LINQ-to-Entities) |
| `Where(...)` takes | `Func<T,bool>` (a compiled delegate) | `Expression<Func<T,bool>>` (a parsed tree) |
| Where filtering happens | in your process, after loading rows | in **SQL**, on the database server |
| Reads from DB | all rows, then filters | only matching rows |

EF Core builds an **expression tree** from `Expression<Func<T,bool>>` and *translates* it into a SQL
`WHERE`. But a plain `Func<T,bool>` is opaque compiled code — EF Core can't read inside it, so it can only
run it **after** pulling rows into memory.

### The bug: `GetQueryableList` takes a `Func`, not an `Expression`

Look carefully at the signature in
[IRepository.cs](../../CashTrax.Recon/CashTrax.Recon.Core/IRepositories/Base/IRepository.cs) and its
implementation in
[Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs):

```csharp
public virtual IQueryable<T> GetQueryableList(
    Func<T, bool> condition,                                   // ← Func, NOT Expression<Func<...>>
    params Expression<Func<T, object>>[] navigationProperties)
{
    IQueryable<T> dbQuery = _cashTraxContext.Set<T>();
    foreach (var navigationProperty in navigationProperties)
        dbQuery = dbQuery.Include(navigationProperty);

    if (condition != null)
        list = dbQuery.AsNoTracking().Where(condition).AsQueryable<T>();   // ← client-side!
    else
        list = dbQuery.AsNoTracking().AsQueryable<T>();
    return list;
}
```

Because `condition` is a `Func<T,bool>`, the compiler binds `.Where(condition)` to **`Enumerable.Where`**
(the in-memory overload), not `Queryable.Where`. That forces EF Core to execute `SELECT * FROM <table>`,
stream **every row** into memory, and only *then* filter with the delegate. The `.AsQueryable<T>()` at the
end re-wraps an in-memory list — it does **not** undo the damage.

A real call site in
[RuleService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/RuleService.cs):

```csharp
var RuleList = _ruleRepository.GetQueryableList(
    x => x.CompanyID == searchFilter.CompanyId,                // looks like it'll be a SQL WHERE...
    x => x.StatusNavigation, x => x.CreatedByNavigation);
// ...later...
RuleList = RuleList.Where(x => x.Name.ToLower().Contains(searchFilter.SearchText.ToLower()));
```

The developer clearly *intended* `CompanyID == ...` to filter in SQL. Instead, the **entire `Rules` table
(joined to two more tables)** is loaded into memory, then filtered. At small data sizes nobody notices; at
scale it's a memory and latency disaster, and it defeats database indexes entirely. Any further `.Where`
(like the `SearchText` one) also runs in memory.

### The fix

Change the parameter type so EF Core can translate it:

```csharp
public virtual IQueryable<T> GetQueryableList(
    Expression<Func<T, bool>> condition,                       // ✅ Expression
    params Expression<Func<T, object>>[] navigationProperties)
{
    IQueryable<T> dbQuery = _cashTraxContext.Set<T>();
    foreach (var navigationProperty in navigationProperties)
        dbQuery = dbQuery.Include(navigationProperty);

    return condition != null ? dbQuery.Where(condition) : dbQuery;   // now binds to Queryable.Where → SQL
}
```

Now `.Where(condition)` binds to `Queryable.Where`, the predicate becomes part of the SQL `WHERE`, and only
matching rows cross the wire. (Expressions vs delegates is taught fully in Part 03.) This one-character-type
change — `Func` → `Expression<Func<...>>` — is the difference between O(table) and O(result).

> **Deferred execution.** An `IQueryable<T>` is a *recipe*, not data. No SQL runs until you enumerate it —
> `ToList()`, `ToListAsync()`, `FirstOrDefault()`, `Count()`, or a `foreach`. That's *why* you can keep
> chaining `.Where`/`.Include`/`.OrderBy` and have it all collapse into one SQL statement at the end — **as
> long as it stays `IQueryable`.** The moment a `Func`-based `Where` (or a `.ToList()`) turns it into an
> `IEnumerable`, the rest runs in memory.

---

<a id="p05-5-7-crud-through-the-generic-repository"></a>

## 5.7 CRUD through the generic repository

[Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs)
implements `IRepository<T>` once, for *every* entity, using generics (`where T : class`). Highlights:

```csharp
public async Task<List<T>> AddListAsync(List<T> entities)     // bulk insert
{
    await _cashTraxContext.Set<T>().AddRangeAsync(entities);
    await _cashTraxContext.SaveChangesAsync();
    return entities;
}

public async Task<IReadOnlyList<T>> GetAllAsync()             // read-only list (note IReadOnlyList — Part 01)
    => await _cashTraxContext.Set<T>().AsNoTracking().ToListAsync();

public virtual async Task<T> GetByIdAsync(int id)            // primary-key lookup, uses the tracker cache
    => await _cashTraxContext.Set<T>().FindAsync(id);

public async Task DeleteAsync(int id)
{
    var entity = await _cashTraxContext.Set<T>().FindAsync(id);
    _cashTraxContext.Set<T>().Remove(entity);                 // state = Deleted
    await _cashTraxContext.SaveChangesAsync();                // emits DELETE
}
```

`FindAsync(id)` is special: it checks the change tracker first and only hits the database on a miss — a free
cache for by-id lookups. Note both `GetByIdAsync` and `DeleteAsync` take **`int`**, which silently mismatches
`long`-keyed entities like `AdjustmentLedger` (§5.11).

### The clever bit: `DeleteByIdsAsync<T>` — bulk delete without loading

Normally deleting N rows means loading N entities then removing them (N+1 queries). This method deletes by
key **without a `SELECT`**, using *stub* entities and reflection:

```csharp
public async Task<int> DeleteByIdsAsync<T>(IEnumerable<long> ids) where T : class
{
    var set = _cashTraxContext.Set<T>();
    var entityType = _cashTraxContext.Model.FindEntityType(typeof(T))!;   // ask the model about T
    var keyProp   = entityType.FindPrimaryKey()!.Properties.Single();     // discover the REAL key
    var keyName   = keyProp.Name;                                         // ...by name (robust!)

    var stubs = ids?.Distinct().Select(id =>
    {
        var stub = Activator.CreateInstance<T>()!;                        // new T() via reflection
        typeof(T).GetProperty(keyName)!.SetValue(stub, id);              // set only the key
        return stub;
    }).ToList() ?? new List<T>();

    if (stubs.Count == 0) return 0;

    set.RemoveRange(stubs);                                               // mark all Deleted
    return await _cashTraxContext.SaveChangesAsync();                     // one batch of DELETEs
}
```

How it works, piece by piece:

- **`Model.FindEntityType(typeof(T))` + `FindPrimaryKey()`** — asks EF Core's model for `T`'s real primary
  key. This is exactly the *robust* key discovery that `UpdateAsync` should have used instead of hardcoding
  `"ID"`.
- **`Activator.CreateInstance<T>()`** — creates a `new T()` when `T` is only known at runtime (reflection).
- **`GetProperty(keyName).SetValue(stub, id)`** — sets *only* the key on the stub; every other property
  stays default.
- **`RemoveRange(stubs)`** — EF Core only needs the key to issue a `DELETE`, so a stub with just the key is
  enough. No `SELECT` is performed.

Its **assumptions**: a single-column primary key (`.Single()` throws on composite keys like
`MatchObjectRuleset`), a parameterless constructor (most scaffolded entities have one), and a key
assignable from `long`. Within those limits it's an elegant, efficient bulk delete. (EF Core 7+ also offers
`ExecuteDeleteAsync` for set-based deletes — a modern alternative worth knowing.)

---

<a id="p05-5-8-raw-sql-stored-procedures-fromsqlraw"></a>

## 5.8 Raw SQL & stored procedures (`FromSqlRaw`)

EF Core doesn't force you to express everything in LINQ. This codebase leans heavily on **stored
procedures** for complex reporting, mapping their results onto **keyless** DTOs. From
[BreaksRepository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/BreaksRepository.cs):

```csharp
var reconIdParam  = new SqlParameter("@ReconID", reconId);
var asofDateParam = new SqlParameter("@AsofDate", asofDate.Date);
var typeParam     = new SqlParameter("@Type", type);

var allBreakTransactions = await _cashTraxContext.BreakTransactionList
    .FromSqlRaw("EXEC [Breaks].[GetBreaksTransactionsFiltered] @ReconID, @AsofDate, @Type",
        reconIdParam, asofDateParam, typeParam)
    .AsNoTracking()
    .ToListAsync();
```

Two things make this work:

1. **`SqlParameter`s, not string concatenation.** Passing values as parameters is what makes this safe from
   **SQL injection** (Part 08). Never interpolate user input into the SQL string.
2. **Keyless result types.** `BreakTransactionList` is a `DbSet<BreakTransactionDTO>` declared in the
   partial context, and the model marks it keyless so EF Core knows it's a *query result*, not a table:

   ```csharp
   // CashTraxContextPartial.cs
   partial void OnModelCreatingPartial(ModelBuilder modelBuilder)
   {
       modelBuilder.Entity<BreakTransactionDTO>().HasNoKey();   // it's a SP/view shape, not a table
       modelBuilder.Entity<ReconTaskListDTO>().HasNoKey();
       // ...
   }
   ```

   `HasNoKey()` tells EF Core "this type has no primary key; never track or update it — just materialize
   rows into it." That's the right tool for stored-procedure and view results. (`FromSqlRaw` has a safer
   sibling, `FromSqlInterpolated`, which parameterizes interpolated values automatically.)

---

<a id="p05-5-9-the-repository-pattern-and-whether-it-s-worth-it"></a>

## 5.9 The Repository pattern (and whether it's worth it)

The **Repository pattern** puts a clean, collection-like interface between business logic and the data
store, so callers say *what* they want, not *how* it's fetched. In this solution the split is physical:

- **The contract lives in `Core`** —
  [IRepository.cs](../../CashTrax.Recon/CashTrax.Recon.Core/IRepositories/Base/IRepository.cs):

  ```csharp
  public interface IRepository<T> where T : class
  {
      Task<IReadOnlyList<T>> GetAllAsync();
      Task<T> GetByIdAsync(int id);
      Task<T> AddAsync(T entity);
      Task<T> UpdateAsync(T entity);
      Task DeleteAsync(int id);
      IQueryable<T> GetQueryableList(Func<T,bool> condition, params Expression<Func<T,object>>[] navs);
      // ...
  }
  ```

- **The implementation lives in `Infrastructure`** — `Repository<T> : IRepository<T>`, using EF Core.
- **Concrete repositories inherit the generic one** and add entity-specific methods. `BreaksRepository`
  extends `Repository<SmaBreak>` and adds `GetBreaksList`, `GetCurrencyByLegalEntity`, etc.:

  ```csharp
  public class BreaksRepository : Repository<SmaBreak>, IBreaksRepository
  {
      public BreaksRepository(CashTraxContext ctx, ILogger<BreaksRepository> logger,
                              ISnapshotRepository snapshotRepo) : base(ctx) { ... }
  }
  ```

**Why wrap EF Core at all?**

| Pro | Con / counter-argument |
|---|---|
| Services depend on an interface in `Core`, never on EF Core → keeps the dependency rule (Part 06) | `DbContext` *already is* a repository (`DbSet<T>`) + unit of work, so the wrapper can be redundant |
| Swappable & unit-testable (fake `IRepository` with no DB) | A leaky abstraction here: `GetQueryableList` returns `IQueryable<T>`, so EF Core *does* leak through |
| One place for cross-cutting data concerns | Generic `Repository<T>` can hide bad queries (the `Func` bug in §5.6) and discourages query-specific tuning |

This repo's repositories are registered in the DI container (interface → implementation), so a controller
asking for `IBreaksService` ultimately gets a `BreaksService` holding an `IBreaksRepository` holding a
`CashTraxContext` — the whole graph built for you (Part 04 / Part 06). The pattern is a reasonable default;
just be aware it isn't free and that returning `IQueryable` partly defeats the "hide the database" goal.

---

<a id="p05-5-10-migrations-scaffolding-where-the-model-came-from"></a>

## 5.10 Migrations & scaffolding (where the model came from)

There are two ways to keep C# entities and the SQL schema in sync:

- **Code-First + Migrations** — you write entities, then `dotnet ef migrations add` generates versioned C#
  migration files that build/alter the schema (`dotnet ef database update`).
- **Database-First / Scaffolding** — the database already exists; you generate entities *from* it with
  `dotnet ef dbcontext scaffold`.

**This project is database-first/scaffolded.** The evidence:

- There is **no `Migrations/` folder** anywhere in the solution.
- `CashTraxContext.cs` is plainly generated: every `DbSet` is `virtual`, `OnModelCreating` carries
  auto-generated constraint names like `"PK__Balances__3214EC27AB37A89F"`, and entities are `partial` with
  full data annotations.
- The `Microsoft.EntityFrameworkCore.Tools` package (with `<PrivateAssets>all</PrivateAssets>`, Part 02)
  provides the `dotnet ef` design-time commands used to (re)scaffold.

A typical re-scaffold command (run from the Infrastructure project) looks like:

```bash
dotnet ef dbcontext scaffold "Name=CashTraxDB" Microsoft.EntityFrameworkCore.SqlServer \
    --context CashTraxContext --output-dir Data --data-annotations
```

The practical upshot: **don't hand-edit `CashTraxContext.cs` or the scaffolded entities for schema
changes** — those changes belong in the database (and the regeneration). The hand-written half lives in
`CashTraxContextPartial.cs` precisely so re-scaffolding doesn't blow it away. The `partial` keyword is what
makes this clean separation possible (Part 01).

---

<a id="p05-5-11-common-pitfalls-several-live-in-this-repo"></a>

## 5.11 Common pitfalls (several live in this repo)

1. **Client-side evaluation via `Func`.** `GetQueryableList(Func<T,bool>, ...)` loads the whole table then
   filters in memory (§5.6). Fix: use `Expression<Func<T,bool>>`. This is the single most impactful bug in
   the data layer.

2. **The hardcoded `"ID"` assumption.** `UpdateAsync`/`UpdateRangeAsync` use `Entry(entity).Property("ID")`,
   which throws for entities keyed `Id` (e.g. `Notification`) and is conceptually wrong for `long`-keyed
   ones. Discover the key from the model like `DeleteByIdsAsync` does
   (`FindEntityType(...).FindPrimaryKey()`).

3. **`int` id parameters on `long` keys.** `GetByIdAsync(int)` / `DeleteAsync(int)` can't address rows in
   `AdjustmentLedger` (key is `long`). Match the parameter type to the key, or make the method generic over
   the key type.

4. **`throw ex;` resets the stack trace.** Many `catch` blocks in `Repository.cs` do `throw ex;`, which
   discards the original stack trace and points logs at the repository instead of the real source. Use bare
   `throw;` (after logging) — same anti-pattern flagged in Part 01.

5. **`SaveChanges` inside a loop.** The buggy `UpdateRangeAsync` saves per row — N transactions, N
   round-trips, no atomicity. Stage all changes, then one `SaveChanges`.

6. **`Set<List<T>>()`.** `UpdateRangeAsync` asks for a `DbSet<List<T>>`, which isn't a mapped entity and
   throws at runtime. The method is effectively dead/broken; prefer `UpdateRangeAsyncs<T>`.

7. **N+1 queries.** Touching a navigation that wasn't `Include`d (in a loop) fires one query per row. Eager
   load what you'll need with `Include`/`ThenInclude` — but don't over-include (huge JOINs) either.

8. **Forgetting the global no-tracking default.** Because `OnConfiguring` sets `NoTracking` globally
   (§5.4), "load → mutate → SaveChanges" writes nothing. You must call `Update()`. Conversely, if you ever
   *want* tracking for a read-modify-write, call `.AsTracking()` explicitly.

9. **Captive `DbContext`.** `DbContext` is scoped and not thread-safe; never inject it (or a scoped repo)
   into a singleton (Part 02 / Part 09).

---

<a id="p05-5-12-check-yourself"></a>

## 5.12 Check yourself

1. What is the difference between `IQueryable<T>` and `IEnumerable<T>`, and why does
   `GetQueryableList(Func<T,bool> condition, ...)` cause the whole table to load into memory? What's the
   one-line fix?
2. Why do `GetAllAsync` and `GetQueryableList` call `AsNoTracking()` — and why is it technically redundant
   in *this* project?
3. What does `SaveChangesAsync` actually do, and what transactional guarantee does a single call give you?
4. `UpdateAsync` uses `Entry(entity).Property("ID")`. Name an entity in this repo where that throws, and
   explain how `DeleteByIdsAsync` avoids the same trap.
5. How does `DeleteByIdsAsync<T>` delete rows *without* first `SELECT`ing them? What does it assume about
   `T`?
6. What does `HasNoKey()` mean, and why is it used for `BreakTransactionDTO` in the partial context?
7. Is this project code-first or database-first? What evidence in the repo tells you?

<details><summary>Answers</summary>

1. `IQueryable<T>` is a query tree translated to SQL and executed in the database; `IEnumerable<T>` runs in
   memory. Because `condition` is a `Func<T,bool>` (not `Expression<Func<T,bool>>`), `.Where(condition)`
   binds to `Enumerable.Where`, which materializes the entire `DbSet` first, then filters in memory. Fix:
   change the parameter to `Expression<Func<T,bool>>` so it binds to `Queryable.Where` and translates to a
   SQL `WHERE`.
2. `AsNoTracking()` skips change-tracking snapshots — faster and prevents accidental writes for read-only
   queries. It's redundant here because `OnConfiguring` already sets
   `UseQueryTrackingBehavior(QueryTrackingBehavior.NoTracking)` globally.
3. It inspects the change tracker, generates the `INSERT`/`UPDATE`/`DELETE` statements for
   `Added`/`Modified`/`Deleted` entities, and runs them in **one implicit transaction** — all-or-nothing.
4. `Notification` (its key is `Id`, not `ID`) — `Property("ID")` throws. `DeleteByIdsAsync` instead asks the
   model: `Model.FindEntityType(typeof(T)).FindPrimaryKey().Properties.Single().Name` to get the real key
   name.
5. It builds *stub* entities via `Activator.CreateInstance<T>()`, sets only the primary-key property on each
   (reflection), and calls `RemoveRange` — EF Core needs only the key to emit a `DELETE`. It assumes a
   single-column PK (`.Single()`), a parameterless constructor, and a key assignable from `long`.
6. `HasNoKey()` marks an entity type as keyless — a query/result shape (from a stored proc or view), never
   tracked or updated. `BreakTransactionDTO` holds the result of the `GetBreaksTransactionsFiltered` stored
   procedure, so it has no primary key.
7. Database-first/scaffolded: there's no `Migrations/` folder, the context/entities are clearly generated
   (auto-named constraints, `virtual` DbSets, full data annotations, `partial` classes), and the
   `EntityFrameworkCore.Tools` package powers `dotnet ef dbcontext scaffold`.
</details>

---

[PROMPTS-FOR-OTHER-AGENTS.md](PROMPTS-FOR-OTHER-AGENTS.md)).


---

<a id="part-06"></a>

# Part 06 — Architecture & Design Patterns

> Goal: understand *how* `CashTrax.Recon` is structured — layered/Clean Architecture, the SOLID
> principles that justify it, the design patterns it uses, and the DTO + AutoMapper machinery that keeps
> the database shape from leaking to clients. Learn the rules **and** the judgement to know when this repo
> bends them.

---

<a id="p06-06-1-the-problem-architecture-solves"></a>

## 06.1 The problem architecture solves

A web API does many unrelated things: parse HTTP, validate input, apply business rules, read/write a
database, serialize JSON, send messages, push real-time updates. If all of that lives in one place, every
change risks every feature, nothing can be tested in isolation, and swapping the database (or the web
framework) means a rewrite.

**Layered / Clean Architecture** is the discipline of separating those concerns into rings and enforcing a
single rule about *which ring may depend on which*. Parts 01 and 02 already showed you the seams (interfaces,
DI, project references); this part names the design and the principles behind it.

The whole idea reduces to one sentence: **dependencies point inward, toward a dependency-free core of
business types and contracts.** Everything else (the database, the web, messaging) is a detail that plugs in
from the outside.

---

<a id="p06-06-2-the-four-projects-and-the-dependency-rule"></a>

## 06.2 The four projects and the dependency rule

The solution under [CashTrax.Recon/](../../CashTrax.Recon/) compiles to four assemblies (Part 02). Each is a
ring with one job:

| Project | Role | Knows about… |
|---|---|---|
| [CashTrax.Recon.Core](../../CashTrax.Recon/CashTrax.Recon.Core/) | Entities, DTOs, interfaces (`IRepositories`), helpers | **nothing** (no project references) |
| [CashTrax.Recon.Infrastructure](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/) | EF Core `DbContext`, repository implementations | Core |
| [CashTrax.Recon.Services](../../CashTrax.Recon/CashTrax.Recon.Services/) | Business logic, mappers, hubs, messaging | Core |
| [CashTrax.Recon.Api](../../CashTrax.Recon/CashTrax.Recon.Api/) | HTTP entry point + DI wiring | Services, Infrastructure |

The `<ProjectReference>` entries (Part 02) are the *physical proof* of the architecture — and the real graph
is more interesting than the linear chain Parts 00/02 drew for simplicity:

```
                 Api            ← composes everything; the only project that
                /   \             references a concrete implementation assembly
          Services   Infrastructure
                \   /
                 Core           ← references nothing; everyone references it
```

Read the actual references:

- [CashTrax.Recon.Services.csproj](../../CashTrax.Recon/CashTrax.Recon.Services/CashTrax.Recon.Services.csproj)
  references **only Core**.
- [CashTrax.Recon.Infrastructure.csproj](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/CashTrax.Recon.Infrastructure.csproj)
  references **only Core**.
- [CashTrax.Recon.Api.csproj](../../CashTrax.Recon/CashTrax.Recon.Api/CashTrax.Recon.Api.csproj) references
  **Services and Infrastructure**.

> **Subtle but important:** `Services` does **not** reference `Infrastructure`. The business logic never sees
> EF Core, `DbContext`, or any concrete repository. It talks only to *interfaces defined in Core*. That's a
> stronger form of Clean Architecture than the "Api→Services→Infrastructure→Core" chain in the overview —
> `Services` and `Infrastructure` are **siblings**, both pointing inward to `Core`, and `Api` is the only
> place where "interface X is implemented by concrete Y" is decided. Keep this picture in your head for the
> rest of the part.

Because project references are a one-way, acyclic graph (Part 02), the compiler **physically forbids**
`Core` from depending on `Infrastructure` or `Services`. The architecture isn't a guideline you must
remember to follow — it's enforced by the build.

---

<a id="p06-06-3-mapping-the-projects-to-clean-architecture-rings"></a>

## 06.3 Mapping the projects to Clean-Architecture rings

"Clean Architecture" draws concentric rings; the rule is the same as above — source-code dependencies only
point inward. Here's how this repo maps:

| Clean ring | Classic name | This repo |
|---|---|---|
| Innermost | Entities / Domain | `Core/Entities` ([BaseEntity.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/BaseEntity.cs), [GroupBreak.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/GroupBreak.cs)) |
| Inner | Use cases / Application + contracts | `Core/IRepositories`, `Core/DTOs`, `Core/Helpers`; the `*Service` classes in `Services` |
| Outer | Interface adapters | `Infrastructure` repositories, `Services/Mapper` (AutoMapper profiles), `Api/Controllers` |
| Outermost | Frameworks & drivers | EF Core, ASP.NET Core, Azure Service Bus, SignalR, Kestrel |

Note one honest wrinkle: in textbook Clean Architecture the *interfaces* (use-case boundaries) and the
*entities* live in different rings. This repo flattens them both into `Core` — entities, DTOs, and the
`IRepository` contracts share one project. That's a common and pragmatic simplification; what matters is the
**direction rule**, which holds.

---

<a id="p06-06-4-why-interfaces-live-in-core-but-implementations-in-infrastructure"></a>

## 06.4 Why interfaces live in Core but implementations in Infrastructure

This is the single most important mechanic in the codebase, and it's the physical expression of the
**Dependency Inversion Principle** (the "D" in SOLID, §06.5).

The *contract* lives in Core:

```csharp
// CashTrax.Recon.Core/IRepositories/Base/IRepository.cs
namespace CashTrax.Recon.Core.IRepositories.Base
{
    public interface IRepository<T> where T : class
    {
        Task<IReadOnlyList<T>> GetAllAsync();
        Task<T> GetByIdAsync(int id);
        Task<T> AddAsync(T entity);
        // ...
    }
}
```

The *implementation* lives in Infrastructure and pulls in EF Core:

```csharp
// CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs
public class Repository<T> : IRepository<T> where T : class
{
    private readonly CashTraxContext _cashTraxContext;   // ← EF Core, an outer-ring detail
    public Repository(CashTraxContext cashTraxContext) => _cashTraxContext = cashTraxContext;
    // ...
}
```

Now follow the dependency arrows for a real business service. [BreaksService.cs](../../CashTrax.Recon/CashTrax.Recon.Services/BreaksService.cs)
needs to read breaks, but it only imports `CashTrax.Recon.Core.IRepositories`:

```csharp
public class BreaksService : IBreaksService
{
    private readonly IBreaksRepository _breaksRepository;          // interface, defined in Core
    public BreaksService(IBreaksRepository breaksRepository, ILogger<BreaksService> logger)
    {
        _breaksRepository = breaksRepository;                      // an implementation is handed in
    }
}
```

`BreaksService` (high-level policy) depends on `IBreaksRepository` (an abstraction in Core). The concrete
`BreaksRepository` (low-level detail, in Infrastructure) *also* depends on that same abstraction by
implementing it. **Both** high- and low-level code depend on the abstraction; neither depends on the other.
That's dependency inversion.

The only place the abstraction is bound to a concrete is the composition root in
[ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs):

```csharp
services.AddTransient<IBreaksService, BreaksService>();
services.AddTransient<IBreaksRepository, BreaksRepository>();
```

"When someone asks for `IBreaksRepository`, give them a `BreaksRepository`." Change that one line to a
different implementation (a cache-backed repo, an in-memory fake for tests) and nothing in `Services`
changes. That is the entire payoff.

---

<a id="p06-06-5-solid-grounded-in-this-code"></a>

## 06.5 SOLID, grounded in this code

SOLID is five principles that, followed together, produce exactly the structure above. Each one has a
concrete witness in this repo.

### S — Single Responsibility

Each class has one reason to change. The request path is split into three roles:

| Layer | Class | Sole responsibility | Evidence |
|---|---|---|---|
| Controller | [BreaksController](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/BreaksController.cs) | HTTP: bind input, delegate, return | `GetBreaks` just deserializes `model` and calls the service |
| Service | [BreaksService](../../CashTrax.Recon/CashTrax.Recon.Services/BreaksService.cs) | Business orchestration + shaping the result envelope | builds `ResponseModel<T>` from repo data |
| Repository | `BreaksRepository` | Data access only | talks to `CashTraxContext` |

Look at how thin the controller really is:

```csharp
[HttpGet("AllBreaks")]
public async Task<ActionResult<ResponseModel<SmaBreakTransaction>>> GetBreaks([FromQuery] string model)
{
    var models = JsonConvert.DeserializeObject<ServerModels>(model);
    var result = await _breaksService.GetBreaks(models);
    return result;
}
```

No SQL, no business rules — it translates HTTP to a service call. (It *does* do JSON deserialization itself,
which is a small SRP smell we revisit in §06.9.)

### O — Open/Closed

Software should be open for extension, closed for modification. The generic `Repository<T>` is the witness:
adding a brand-new entity needs a **new** repository/service pair (`TurboMatchRepository`,
`SnapshotRepository`, …) registered in `ServiceCollectionExtension`, but you never edit the base
`Repository<T>` to do it. The ever-growing list of `AddTransient<I…, …>()` lines is "extension without
modification" in action. Several methods on `Repository<T>` are `virtual` (`public virtual async Task<T>
AddAsync`), so a specific repository can override one behavior without touching, or breaking, the rest.

### L — Liskov Substitution

Anywhere an `IRepository<T>` is expected, a `Repository<T>` (or a subclass that overrides a `virtual`
method) must work without callers noticing. Because the interface promises `Task<T> AddAsync(T entity)` and
the implementation honors exactly that contract, `BreaksService` can hold the interface and never care which
concrete instance the container injected. Substitutability is also what makes a fake repository in a unit
test a drop-in for the real one.

### I — Interface Segregation

Prefer many small, focused interfaces over one fat "do-everything" interface, so implementers only depend on
methods they actually use. This repo is full of small contracts:

```csharp
public interface IBreaksService          // 3 methods
{
    Task<ResponseModel<SmaBreakTransaction>> GetBreaks(ServerModels models);
    Task<ResponseModel<CurrencyDTO>> GetCurrencyByLegalEntity(ServerModels model);
    Task<ResponseModel<BreakTransactionDTO>> GetBreaksList(ServerModels model, string type);
}

public interface IPublisher              // a focused messaging contract
{
    void Publish(string queueName, ParamsToPublish message);
    Task PublishAsync(string queueName, ParamsToPublish message, CancellationToken cancellationToken = default);
    // ...
}
```

`IReconNotificationHubService`, `IAIPayloadBuilder`, `IGroupByRepository` — the
[Interface folder](../../CashTrax.Recon/CashTrax.Recon.Services/Interface/) and
[IRepositories folder](../../CashTrax.Recon/CashTrax.Recon.Core/IRepositories/) are deliberately narrow. A
controller that only needs breaks injects only `IBreaksService`.

### D — Dependency Inversion

Already shown in §06.4: high-level `Services` depend on `Core` abstractions; low-level `Infrastructure`
implements them; `Api` wires the two. The fact that `Services.csproj` references only `Core` (§06.2) means
the principle is *enforced by the build*, not just respected by convention.

> **Deep note — this is an *anemic domain model*, on purpose.** Look again at the entities:
> [BaseEntity](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/BaseEntity.cs) and
> [GroupBreak](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/GroupBreak.cs) are pure *data* — properties
> and EF attributes, **no behavior**. All the rules and orchestration live in the `*Service` classes. In
> classic Domain-Driven Design this is called an **anemic domain model** (the entities are "anemic" because
> they have no methods), and purists treat it as an anti-pattern: behavior that operates on an entity's data
> ideally lives *on* the entity. The pragmatic counter-view — and the one this repo takes — is that a
> data-mapping-heavy CRUD/reporting system is simpler to reason about when entities stay as thin persistence
> records and the logic sits in a transaction-script-style service layer. It's a legitimate trade-off, not an
> accident: know the name, know the critique, and know why a reconciliation API reasonably chooses it.

---

<a id="p06-06-6-the-design-patterns-present-in-this-repo"></a>

## 06.6 The design patterns present in this repo

You've now met most of these in passing. Here is the catalogue with a one-line "where to look."

| Pattern | What it does | In this repo |
|---|---|---|
| **Repository** | hide data access behind an interface | `IRepository<T>` / `Repository<T>`, `IBreaksRepository` / `BreaksRepository` |
| **Unit of Work** | one atomic "save all changes" boundary | the EF Core `CashTraxContext` + `SaveChangesAsync()` (Part 05) |
| **Dependency Injection** | the container builds object graphs | [ServiceCollectionExtension.cs](../../CashTrax.Recon/CashTrax.Recon.Api/ServiceCollectionExtension.cs) |
| **DTO** | a wire-shaped object decoupled from entities | `Core/DTOs/*` (§06.7) |
| **Mapper / Adapter** | convert entity ↔ DTO | AutoMapper profiles in `Services/Mapper` (§06.8) |
| **Publisher (Pub/Sub)** | hand work to a queue without a direct call | `IPublisher` / `Publisher` over Service Bus (Part 07) |
| **Extension methods as composition** | compose registration as `services.RegisterServices()` | the `static` `RegisterServices(this IServiceCollection)` |
| **Hosted / Background Service** | run work off the request thread | the (currently commented-out) `AddHostedService<…>` block (Part 07) |
| **Middleware (chain of responsibility)** | each stage handles or passes the request on | the `Program.cs` pipeline + `ExceptionHandlingMiddleware` (Parts 04/08) |

Three of these deserve a closer look now:

- **Unit of Work** is the pattern people most often miss here, because there's no class literally named
  `UnitOfWork` — the EF Core `CashTraxContext` *is* one. A Unit of Work tracks every change made in a logical
  operation and can commit them as **one atomic batch** via a single `SaveChangesAsync()` (Part 05). Because
  the context is registered **scoped** (one per HTTP request, Part 02), every repository resolved during that
  request shares the *same* context instance — the raw material for request-wide atomicity.

  > **But this repo doesn't actually realize that benefit — an honest deep dive.** Look at the base
  > [Repository&lt;T&gt;](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs):
  > *every* mutating method calls `SaveChangesAsync()` **itself**, immediately:
  >
  > ```csharp
  > public virtual async Task<T> AddAsync(T entity)
  > {
  >     await _cashTraxContext.Set<T>().AddAsync(entity);
  >     await _cashTraxContext.SaveChangesAsync();   // ← commits right here
  >     return entity;
  > }
  > ```
  >
  > Calling `SaveChanges` inside each repository method is a well-known Repository-pattern smell: it commits
  > eagerly, so a service that performs two repository writes produces **two separate transactions**, not one
  > atomic unit — if the second fails, the first is already persisted. The clean alternative is to let
  > repositories only *stage* changes and have **one** `SaveChangesAsync()` at the end of the use case (often
  > exposed as an explicit `IUnitOfWork.CommitAsync()` or a single call in the service). So: the *capability*
  > of a Unit of Work is present (the shared scoped `DbContext`), but the *discipline* that makes it useful is
  > not. That shared-scope detail is still why the lifetimes in §06.10 matter — break the scope and even the
  > per-call saves stop being coherent.
- The big commented-out block in `ServiceCollectionExtension.cs` (`// services.AddHostedService<…>()`,
  the `Channel.CreateUnbounded<…>()` singletons) is the **background-processing** subsystem, currently
  disabled. Part 07 explains hosted services and channels; for architecture purposes, note that they're
  registered the same way everything else is — through DI — so turning them on is a wiring change, not a
  redesign.
- `RegisterServices` being an **extension method** on `IServiceCollection` is itself the composition pattern:
  it lets `Program.cs` write `builder.Services.RegisterServices();` and keep the long registration list out
  of the host file (Part 01 §1.14).

> **What "composition root" means.** The *composition root* is the single place in an application where the
> object graph is wired together — where abstractions are bound to concretes — and it should sit as close to
> the entry point as possible. In this repo that's `Program.cs` plus the `RegisterServices()` extension it
> calls: it's the **only** code that says "`IBreaksRepository` ⇒ `BreaksRepository`." Everything else just
> *declares dependencies* (constructor parameters) and lets the container supply them. Keeping all the
> `new`-ing in one root is what lets the inner rings stay ignorant of concretes — it's the practical
> enforcement of Dependency Inversion (§06.5). When the DI container then constructs a `BreaksController`, it
> recursively builds the whole chain `BreaksController → BreaksService → IBreaksRepository → CashTraxContext`
> for you, each with its correct lifetime (the walkthrough in Part 02 §2.9).

---

<a id="p06-06-7-dtos-vs-entities-why-two-shapes-for-the-same-thing"></a>

## 06.7 DTOs vs Entities — why two shapes for "the same thing"

An **entity** is a class mapped to a database table; a **DTO** (Data Transfer Object) is a class shaped for
crossing the API boundary. They look similar, and beginners ask "why not just return the entity?" Four
reasons:

1. **Don't leak the database shape.** Entities carry EF Core concerns — keys, foreign keys, navigation
   properties, lazy-loading `virtual` members. Serializing one can pull half the object graph or trigger
   surprise queries.
2. **Security / over-posting.** An entity may hold fields a client should never see or set (audit columns,
   internal flags). A DTO exposes exactly the fields the contract intends.
3. **Versioning.** The API contract (DTO) can stay stable while the table (entity) evolves, and vice versa.
4. **Shaping.** A DTO can *flatten* a graph — pull `CustodianAccount.DisplayName` up into one `AccountName`
   string — so the client gets a flat, convenient object instead of nested entities.

Compare a real pair. The **entity** [GroupBreak](../../CashTrax.Recon/CashTrax.Recon.Core/Entities/GroupBreak.cs)
is full of persistence concerns:

```csharp
[Table("GroupBreaks", Schema = "Recon")]
public partial class GroupBreak
{
    [Key] public int ID { get; set; }
    public int GroupID { get; set; }
    public long? CashLedgerID { get; set; }
    public int CustodianAccountID { get; set; }

    [ForeignKey("CashLedgerID")]
    public virtual SmaCashLedger? CashLedger { get; set; }          // navigation property
    [ForeignKey("CustodianAccountID")]
    public virtual CustodianAccount CustodianAccount { get; set; } = null!;
    [ForeignKey("CustodyLedgerID")]
    public virtual SmaCustodyLedger? CustodyLedger { get; set; }
}
```

The **DTO** [GroupBreakTransactionDTO](../../CashTrax.Recon/CashTrax.Recon.Core/DTOs/GroupBreakTransactionDTO.cs)
is flat, attribute-free, and client-shaped:

```csharp
public class GroupBreakTransactionDTO
{
    public int ID { get; set; }
    public int GroupID { get; set; }
    public int CustodianAccountID { get; set; }
    public string? AccountName { get; set; }     // flattened from CustodianAccount.DisplayName
    public decimal? CashAmount { get; set; }      // flattened from CashLedger.Amount
    public decimal? CustodyAmount { get; set; }   // flattened from CustodyLedger.Amount
    public string? Currency { get; set; }
    public int? CurrencyID { get; set; }
    // ...no [Table], no [ForeignKey], no virtual navigation properties
}
```

The DTO has no `virtual` navigation, no `[Table]`/`[Key]`/`[ForeignKey]`, and *adds* convenience fields
(`AccountName`, `CashAmount`) that don't exist as columns on `GroupBreaks` — they're computed by reaching
into related rows. That reaching-and-flattening is exactly what the mapper (§06.8) does.

### The `ResponseModel<T>` envelope

Most read endpoints don't return a bare DTO or list — they wrap it in a generic envelope so the client also
gets paging metadata. The envelope lives in
[ServerModels.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Helpers/ServerModels.cs):

```csharp
public class ResponseModel<T>
{
    public int TotalCount { get; set; }
    public int PageCount { get; set; }
    public int Page { get; set; }
    public int PageSize { get; set; }
    public int? ModuleID { get; set; }
    public List<GroupByOptionDto> group_by_options { get; set; } = new();
    public object returnData { get; set; }     // the actual payload
}
```

`BreaksService.GetBreaks` builds one of these:

```csharp
var data = await _breaksRepository.GetBreaks(models);
return new ResponseModel<SmaBreakTransaction>
{
    Page = data.Page, PageCount = data.PageCount, PageSize = data.PageSize,
    TotalCount = data.TotalCount, returnData = data
};
```

> **A real smell to notice (forward to §06.9 / Part 04):** `returnData` is typed `object`, not `List<T>`.
> The `<T>` on `ResponseModel<T>` is therefore *decorative* — the compiler can't check that what you put in
> `returnData` matches `T`. The commented-out `//public List<T> returnData { get; set; }` right below it
> shows someone deliberately widened it to `object` (probably to stuff non-list payloads in). That trades
> type-safety for flexibility. The sibling envelopes (`CustomGroupResponseModel<T>`,
> `TransactionCountResponseModel<T>`) extend it via inheritance — a clean use of generics + inheritance for
> response variants.

---

<a id="p06-06-8-automapper-entity-dto-without-hand-written-copy-code"></a>

## 06.8 AutoMapper — entity ⇄ DTO without hand-written copy code

Flattening `GroupBreak` into `GroupBreakTransactionDTO` by hand means dozens of `dto.X = entity.Y` lines per
type, repeated for every mapping, and easy to forget when a field is added. **AutoMapper** is a convention-
based mapper: name-matching properties copy automatically, and you only spell out the exceptions.

### Registration (the composition root)

[Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) registers it once:

```csharp
builder.Services.AddAutoMapper(cfg =>
{
    cfg.ShouldMapProperty = p => p.GetMethod != null && (p.GetMethod.IsPublic || p.GetMethod.IsAssembly);
}, AppDomain.CurrentDomain.GetAssemblies());
```

Two things are happening:

- **Assembly scanning.** `AppDomain.CurrentDomain.GetAssemblies()` tells AutoMapper to look through every
  loaded assembly and auto-register every class that derives from `Profile`. That's how all the
  `*MappingProfile` classes in [Services/Mapper](../../CashTrax.Recon/CashTrax.Recon.Services/Mapper/) get
  picked up without naming each one.
- **`ShouldMapProperty`.** By default AutoMapper maps only *public* properties. This config widens it to also
  map properties whose getter is `internal` (`IsAssembly` means assembly-internal). It's a deliberate
  override; know it's there, because it changes which members participate in mapping.

`IMapper` is then injectable anywhere. [AdjustmentLedgerService](../../CashTrax.Recon/CashTrax.Recon.Services/AdjustmentLedgerService.cs)
takes it by constructor and uses it both directions:

```csharp
public AdjustmentLedgerService(IAdjustmentLedgerRepository repo, ILogger<AdjustmentLedgerService> logger, IMapper mapper)
{ _mapper = mapper; /* ... */ }

var entity = _mapper.Map<List<AdjustmentLedger>>(adjustment);            // DTO  → entity (inbound)
var result = _mapper.Map<List<AdjustmentLedgerResponseDTO>>(createdEntities);  // entity → DTO (outbound)
```

### A profile (the rules)

A `Profile` subclass declares the maps. The simple ones are one line; the interesting ones override members:

```csharp
// Services/Mapper/AdjustmentLedgerMappingProfile.cs — trivial, name-matched both ways
public class AdjustmentLedgerMappingProfile : Profile
{
    public AdjustmentLedgerMappingProfile()
    {
        CreateMap<AdjustmentLedger, AdjustmentLedgerDTO>().ReverseMap();
        CreateMap<AdjustmentLedger, AdjustmentLedgerResponseDTO>().ReverseMap();
    }
}
```

```csharp
// Services/Mapper/GroupBreakMappingProfile.cs — the flattening map for §06.7
CreateMap<GroupBreak, GroupBreakTransactionDTO>()
    .ForMember(x => x.CustodianAccountID, opt => opt.MapFrom(x => x.CustodianAccount.ID))
    .ForMember(x => x.AccountName,       opt => opt.MapFrom(x => x.CustodianAccount.DisplayName))
    .ForMember(x => x.CashAmount,        opt => opt.MapFrom(x => x.CashLedger != null ? x.CashLedger.Amount : null))
    .ForMember(x => x.CustodyAmount,     opt => opt.MapFrom(x => x.CustodyLedger != null ? x.CustodyLedger.Amount : (decimal?)null))
    // ...
    .ReverseMap();
```

- **`CreateMap<A, B>()`** — "I want to map `A` to `B`"; name-matching properties (`ID`, `GroupID`) wire up
  automatically.
- **`.ForMember(dest, opt => opt.MapFrom(src => …))`** — override one destination member, here to *flatten*
  a navigation property (`CustodianAccount.DisplayName → AccountName`) with null-guards.
- **`.ReverseMap()`** — also generate the `B → A` map, so the same profile handles inbound DTOs.

### Manual mapping still exists too

Not everything goes through AutoMapper. `BreaksService` builds its `ResponseModel<T>` by hand (the
property-by-property copy in §06.7). And note the gravestone file
[GroupBreakMapper.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Mapper/GroupBreakMapper.cs):

```csharp
// This static mapper class has been removed. AutoMapper is now resolved via DI.
```

That one-line file records a real migration: hand-written `static` mappers → DI-resolved AutoMapper. The repo
is mid-transition, which is why both styles coexist.

### AutoMapper vs manual mapping

| | AutoMapper | Manual mapping |
|---|---|---|
| Boilerplate | minimal for name-matched props | one line per property |
| Refactor safety | a renamed/added prop may silently stop mapping | compiler flags the break |
| Discoverability | indirection: copy logic isn't where you read it | the copy is right there |
| Complex flattening | expressive (`ForMember`/`MapFrom`) but easy to get subtly wrong | verbose but explicit |
| Startup cost | reflection + profile validation | none |

Rule of thumb the codebase roughly follows: AutoMapper for entity⇄DTO shape conversion, hand-written code
for assembling envelopes and anything with real logic.

---

<a id="p06-06-9-where-this-repo-deviates-from-clean-theory-be-honest"></a>

## 06.9 Where this repo deviates from clean theory (be honest)

Architecture is judgement, not dogma. These are genuine deviations in *this* code — recognize them, and know
the "clean" alternative, but don't assume every deviation is a bug.

1. **Controllers do their own JSON (de)serialization.** `BreaksController` receives `model` as a `string` and
   calls `JsonConvert.DeserializeObject<ServerModels>(model)` itself, instead of letting ASP.NET model-bind a
   typed parameter. That mixes a transport concern into the controller and bypasses model validation. The
   clean version binds `[FromBody] ServerModels model` (or a typed `[FromQuery]`) and lets the framework
   deserialize. (See Part 04 on model binding.)

2. **Dual JSON libraries.** The controller uses **Newtonsoft.Json** (`JsonConvert`) while the framework's
   `AddJsonOptions`/`UtcDateTimeConverter` and the exception middleware use **System.Text.Json**. Two
   serializers with different attributes and defaults coexist (Part 02 §2.4). Pick one per boundary and know
   which is active.

3. **A service that lives in Infrastructure.** `ICtinCallbackService` is declared in
   [Core/IRepositories](../../CashTrax.Recon/CashTrax.Recon.Core/IRepositories/ICtinCallbackService.cs) — a
   *service* contract filed under the *repository* folder — and its implementation
   [CtinCallbackService](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/CtinCallbackService.cs)
   lives in **Infrastructure**, registered as
   `AddScoped<ICtinCallbackService, …Infrastructure.Repositories.CtinCallbackService>()`. It's named like a
   service but sits with data access because it does raw SQL/blob work. The layering rule still holds (Core
   defines the contract; Infrastructure implements it), but the *naming and folder* blur the
   service/repository distinction.

4. **The decorative `<T>` envelope.** `ResponseModel<T>.returnData` is typed `object` (§06.7), so the generic
   parameter buys no compile-time safety. Honest trade: flexibility over type-checking.

5. **Anti-patterns carried over from earlier parts.** The `catch (Exception ex) { throw ex; }` in
   `Repository.cs` resets the stack trace (Part 01 §1.12), and `BreaksService` has empty
   `catch { throw; }` blocks that add nothing. Several services swallow then rethrow without logging. None of
   these are *architecture* failures, but reading critically is part of the job.

6. **A latent mapping bug.** In `GroupBreakMappingProfile`, two consecutive lines target the **same**
   destination member:

   ```csharp
   .ForMember(x => x.Currency, opt => opt.MapFrom(x => /* ... */ .Currency.AlphabeticCode))   // string code
   .ForMember(x => x.Currency, opt => opt.MapFrom(x => /* ... */ .CurrencyID))                // numeric id!
   ```

   The second `ForMember` overwrites the first, so `Currency` (a `string`) ends up holding the numeric
   `CurrencyID`, and the DTO's actual `CurrencyID` property is never populated — the second line almost
   certainly meant `x => x.CurrencyID`. This is exactly the "silent" failure mode the AutoMapper-vs-manual
   table warned about: a copy/paste slip the compiler can't catch.

The lesson: layered architecture gives you *seams* and *enforced direction*. It does not automatically give
you correct names, correct mappings, or correct error handling — those still take care.

---

<a id="p06-06-10-common-pitfalls"></a>

## 06.10 Common pitfalls

- **Returning entities from controllers.** Serializing an EF entity drags navigation properties (and can fire
  extra queries). Always project to a DTO at the boundary — that's what the `Mapper` profiles are for.
- **Putting business logic in the controller or the repository.** Logic belongs in `Services`. A controller
  that computes, or a repository that decides rules, breaks Single Responsibility and becomes untestable.
- **Letting `Services` reference `Infrastructure`.** It currently doesn't (§06.2). Adding such a reference to
  "just use a repository directly" would couple business logic to EF Core and quietly kill Dependency
  Inversion. Depend on the Core interface and register the impl in `Api`.
- **Trusting AutoMapper blindly.** Name mismatches and `ForMember` typos fail silently (see the Currency bug).
  For any non-trivial profile, add an AutoMapper *configuration validation* test (`AssertConfigurationIsValid`)
  so missing/duplicate maps fail the build, not production.
- **`.ReverseMap()` on inbound maps.** Almost every profile here ends in `.ReverseMap()`, which auto-generates
  the DTO→entity direction. That's convenient for reads, but it means an incoming DTO can write *every*
  name-matched property onto an entity — including `ID`, foreign keys, or audit columns the client should
  never set (over-posting, §06.7). When you map a DTO *into* an entity you intend to persist, prefer mapping
  onto a fresh entity and explicitly `Ignore()` keys/audit fields, rather than reverse-mapping straight onto a
  tracked row. The flattening `ForMember` rules you wrote for the forward map also don't automatically invert,
  so the reverse direction may silently do something different from what you'd hand-write.
- **Captive dependencies via lifetimes.** Registering everything `Transient`/`Scoped` is fine, but injecting a
  `Scoped` repository (which holds the `Scoped` `DbContext`) into a `Singleton` captures it forever — the
  classic bug from Part 02 §2.8. Watch the `AddSingleton<WebSocketManager>` / channel registrations.
- **Mistaking deviation for defect.** The dual-serializer and Infrastructure-resident `CtinCallbackService`
  choices are *defensible*. Flag them, understand the trade, but don't "fix" working code on style grounds
  alone.

---

<a id="p06-06-11-check-yourself"></a>

## 06.11 Check yourself

1. State the one rule that defines this architecture, and name the mechanism that *physically enforces* it.
2. The Part 00 overview draws `Api→Services→Infrastructure→Core`. What does the **real** `.csproj` reference
   graph look like, and why is the difference a *stronger* form of the architecture?
3. Why do the `IRepository`/`IBreaksRepository` interfaces live in `Core` while their implementations live in
   `Infrastructure`? Which SOLID letter is that?
4. Give a concrete example from this repo of Single Responsibility across the controller → service →
   repository path.
5. List three reasons `GroupBreakTransactionDTO` exists instead of just returning the `GroupBreak` entity.
6. What two things does the `AddAutoMapper(cfg => …, AppDomain.CurrentDomain.GetAssemblies())` call actually
   do, and what does the `ShouldMapProperty` line change?
7. Name two honest deviations from "clean theory" in this codebase and the cleaner alternative for each.

<details><summary>Answers</summary>

1. **Source-code dependencies point inward, toward a dependency-free `Core`.** It's enforced by the
   compiler: project references form a one-way acyclic graph, so `Core` *cannot* reference `Infrastructure`
   or `Services` (it would create a cycle).
2. The real graph is a **diamond**: `Services → Core` and `Infrastructure → Core` (siblings), with
   `Api → Services` **and** `Api → Infrastructure`. `Services` never references `Infrastructure`, so the
   business logic depends only on Core abstractions — a purer Dependency Inversion than a linear chain where
   Services could see Infrastructure directly.
3. So that high-level code (Services) and low-level code (Infrastructure) both depend on an **abstraction**
   in Core, not on each other; the binding happens only in `Api`'s DI registration. That's the **Dependency
   Inversion Principle (D)**.
4. `BreaksController` only deserializes input and delegates; `BreaksService` orchestrates and builds the
   `ResponseModel<T>` envelope; `BreaksRepository` only touches `CashTraxContext`. Each has one reason to
   change.
5. Any three of: don't leak DB shape / navigation properties; security & over-posting protection; independent
   versioning of contract vs table; flattening/shaping (e.g. `AccountName`, `CashAmount` computed from related
   rows).
6. (a) Scans all loaded assemblies and auto-registers every `Profile` subclass (the `*MappingProfile`
   classes). (b) Registers `IMapper` for injection. The `ShouldMapProperty` line widens mapping from *public*
   getters only to also include *internal* (`IsAssembly`) getters.
7. Examples: controllers do their own `JsonConvert.DeserializeObject` (let ASP.NET model-bind a typed
   parameter instead); two JSON libraries coexist (standardize per boundary); `ICtinCallbackService` is a
   "service" filed under `IRepositories` and implemented in `Infrastructure` (name/locate it as a repository,
   or move it to a services contract); `ResponseModel<T>.returnData` is `object` (type it `List<T>` for real
   generic safety).
</details>

---

pub/sub, SignalR hubs, hosted services, and the `Channel<T>` plumbing this part kept forward-referencing).


---

<a id="part-07"></a>

# Part 07 — Messaging, Real-time & Background Processing

> Goal: understand how `CashTrax.Recon` does work *off the HTTP request thread* — Azure Service Bus for
> durable cross-process job handoff, `IHostedService`/`BackgroundService` for long-running workers,
> `System.Threading.Channels` for in-process producer/consumer pipelines, and SignalR (plus raw WebSockets)
> for pushing live progress back to the browser. Learn each mechanism from first principles, see exactly
> where it lives in this repo, and understand why most of the worker pipeline is currently **commented out**.

---

<a id="p07-07-1-the-problem-why-you-can-t-do-everything-in-the-request"></a>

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

<a id="p07-07-2-synchronous-vs-asynchronous-communication"></a>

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

<a id="p07-07-3-the-moving-parts-at-a-glance"></a>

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

<a id="p07-07-4-azure-service-bus-queues-vs-topics"></a>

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

<a id="p07-07-5-the-servicebusclient-one-singleton-with-retry"></a>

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

<a id="p07-07-6-the-producer-ipublisher-publisher"></a>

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

<a id="p07-07-7-the-consumer-servicebusprocessor-inside-a-backgroundservice"></a>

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

<a id="p07-07-8-hosted-services-backgroundservice-and-the-pipeline-that-s-switched-off"></a>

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

<a id="p07-07-9-system-threading-channels-the-in-process-pipeline"></a>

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

<a id="p07-07-10-the-in-process-orchestrator-reconworkflowmanager"></a>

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

<a id="p07-07-11-signalr-pushing-results-back-to-the-browser"></a>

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

<a id="p07-07-12-the-websocket-auth-handshake-accesstoken-query-string"></a>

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

<a id="p07-07-13-two-real-time-stacks-a-migration-in-progress"></a>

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

<a id="p07-07-14-the-end-to-end-async-workflow-intended"></a>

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

<a id="p07-07-15-common-pitfalls"></a>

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

<a id="p07-07-16-check-yourself"></a>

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

Azure AD B2C validation (`scp`/`tfp` checks, the dev auth handler), Key Vault secret loading, CORS for the SPA
and WebSockets, Serilog → Blob logging, and the commented-out exception-handling middleware this part kept
referencing.


---

<a id="part-08"></a>

# Part 08 — Security, Configuration & Cross-cutting Concerns

> Goal: understand the concerns that cut *across* every request in `CashTrax.Recon` — who you are
> (**authentication**), what you're allowed to do (**authorization**), where secrets come from (**Azure
> Key Vault**), which browsers may call the API (**CORS**), how the app records what happened (**Serilog →
> Blob logging**), and how failures are (or aren't) turned into clean HTTP responses (**centralized error
> handling**). Every concept is grounded in the real auth block, Key Vault bootstrap, and middleware in
> [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs).

---

<a id="p08-08-1-what-cross-cutting-means"></a>

## 08.1 What "cross-cutting" means

Most of this course taught **vertical** slices: a controller calls a service, which calls a repository,
which hits the database (Parts 04–06). A **cross-cutting concern** is something that applies *horizontally*
to **every** slice regardless of what it does — you don't want each controller re-implementing "check the
caller is logged in" or "log the error." Instead these concerns live in **one** place:

| Concern | Question it answers | Where it lives in this repo |
|---|---|---|
| Authentication (AuthN) | *Who is making this request?* | `AddJwtBearer` / `DevAuthHandler` in [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) |
| Authorization (AuthZ) | *Is this user allowed to do this?* | `[Authorize]` attributes + `AddAuthorization()` |
| Configuration & secrets | *Where do connection strings / keys come from?* | Key Vault bootstrap + [SecretService.cs](../../CashTrax.Recon/CashTrax.Recon.Core/SecretService.cs) |
| CORS | *Which web origins may call us?* | the `cashtraxuiOrigins` policy |
| Logging / observability | *What happened, and when?* | Serilog config → Console + Azure Blob |
| Error handling | *How do exceptions become HTTP responses?* | [ExceptionHandlingMiddleware.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Middleware/ExceptionHandlingMiddleware.cs) (currently disabled) |

Almost all of them are wired as **middleware** (Part 04 §04.x): ordered steps in the request pipeline. So the
order in `Program.cs` is not decoration — it's behavior. We'll come back to that in §08.9.

---

<a id="p08-08-2-authentication-vs-authorization-the-two-questions"></a>

## 08.2 Authentication vs Authorization — the two questions

These two words are constantly confused. Keep them apart:

- **Authentication (AuthN)** — *establishing identity*. "Prove you are who you say you are." The output is a
  **`ClaimsPrincipal`**: a bag of **claims** (key/value facts) like `sub=alice`, `scp=user_impersonation`.
- **Authorization (AuthZ)** — *granting access*. Given an established identity, "are you allowed to call
  this endpoint?" The output is a yes/no decision.

You always authenticate **first** (figure out who they are), then authorize (decide what they may do). In
`Program.cs` that ordering is literal:

```csharp
app.UseAuthentication();   // AuthN: read & validate the token, build ClaimsPrincipal
app.UseAuthorization();    // AuthZ: enforce [Authorize] using that principal
```

Flip those two lines and authorization runs before anyone has been identified — every `[Authorize]` endpoint
would reject every request. (Part 04 covered the pipeline; this is the most consequential ordering rule in it.)

---

<a id="p08-08-3-jwt-bearer-tokens-what-s-actually-in-the-token"></a>

## 08.3 JWT bearer tokens — what's actually in the token

In production this API authenticates with **JWTs** (JSON Web Tokens) issued by **Azure AD B2C**. A JWT is a
string with three dot-separated, Base64URL-encoded parts:

```
eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9 . eyJzdWIiOiJhbGljZSIsInNjcCI6InVzZXJfaW1wZXJzb25hdGlvbiJ9 . <signature>
└────────── header ──────────┘   └──────────────── payload (claims) ────────────────┘   └ signature ┘
```

| Part | Contains | Why it matters |
|---|---|---|
| **Header** | algorithm (`RS256`), token type | tells the server how the signature was made |
| **Payload** | the **claims**: `sub`, `scp`, `tfp`, `iss`, `aud`, `exp`, … | the actual facts about the user |
| **Signature** | an RSA signature over header+payload | proves the token wasn't tampered with and came from the issuer |

The crucial property: a JWT is **signed, not encrypted**. Anyone can read the claims (paste one into
jwt.ms), but **only the issuer** (B2C) holds the private key, so nobody can forge or alter one. The server
validates the signature against the issuer's **public** key — which it fetches automatically from the
`Authority` URL's `/.well-known/openid-configuration` metadata. This is why the token is **self-contained**
and **stateless**: the API needs no session store and no database lookup to trust it (a property Part 09
leans on heavily for horizontal scaling).

---

<a id="p08-08-4-addjwtbearer-the-standard-validations"></a>

## 08.4 `AddJwtBearer` — the standard validations

The production branch of `Program.cs` wires JWT validation:

```csharp
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(options =>
    {
        options.Authority = secretService.GetSecret("Jwt-Authority");   // who issues & signs tokens

        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer   = true,
            ValidIssuer      = secretService.GetSecret("Jwt-ValidIssuer"),
            ValidateAudience = true,
            ValidAudience    = secretService.GetSecret("Jwt-ValidAudience"),
            ValidateLifetime = true,
            NameClaimType    = "sub"   // the user id for SignalR (Part 07)
        };
        // …Events below (§08.5)…
    });
```

Each validation closes a specific attack:

| Setting | Checks | Stops |
|---|---|---|
| `Authority` | downloads signing keys from B2C; the **signature** is verified against them | forged / tampered tokens |
| `ValidateIssuer` + `ValidIssuer` | the `iss` claim equals our expected issuer | a token issued by *some other* B2C tenant/app |
| `ValidateAudience` + `ValidAudience` | the `aud` claim names *this* API | a valid token meant for a **different** API being replayed here |
| `ValidateLifetime` | `exp`/`nbf` are in range (small clock skew allowed) | replay of an **expired** token |
| `NameClaimType = "sub"` | which claim becomes `User.Identity.Name` / `Context.UserIdentifier` | (not security — wiring; makes `Clients.User(id)` work, Part 07 §07.11) |

All the values come from **Key Vault** via `SecretService` (§08.7), not from `appsettings.json` — so issuer
and audience aren't baked into source control.

---

<a id="p08-08-5-the-b2c-custom-checks-ontokenvalidated"></a>

## 08.5 The B2C custom checks: `OnTokenValidated`

Validating issuer/audience/lifetime proves the token is *authentic and current*. This app adds two
**application-specific** authorization checks via the `OnTokenValidated` event — a callback that fires after
the standard validation succeeds but before the request proceeds:

```csharp
OnTokenValidated = context =>
{
    var claims = context.Principal.Claims;

    var scope = claims.FirstOrDefault(c => c.Type == "scp")?.Value;
    if (scope == null || !scope.Contains("user_impersonation"))
        context.Fail("Missing required scope: user_impersonation");

    var tfp = claims.FirstOrDefault(c => c.Type == "tfp")?.Value;
    if (tfp != "B2C_1_cashtrax_susi")
        context.Fail("Invalid B2C policy. Expected: B2C_1_cashtrax_susi");

    return Task.CompletedTask;
}
```

- **`scp` (scope)** — OAuth scopes describe *what the token is permitted to do*. The API insists the token
  was granted `user_impersonation` (a delegated permission: "act on behalf of the signed-in user").
- **`tfp` (trust framework policy)** — for **Azure AD B2C**, this names the **user-flow/policy** that issued
  the token. B2C apps can have several policies (sign-up/sign-in, password reset, profile edit). This app
  only trusts tokens minted by the `B2C_1_cashtrax_susi` *sign-up-sign-in* ("susi") flow — a token from the
  password-reset flow would be rejected even though it's otherwise valid.
- **`context.Fail(...)`** turns the request into a 401, with the message logged. (These are *event-style
  callbacks* — the `JwtBearerEvents` delegate pattern noted in Part 03.)

> This is **claims-based authorization** done imperatively. The idiomatic alternative is an authorization
> **policy** (`AddAuthorization(o => o.AddPolicy("B2CUser", p => p.RequireClaim("tfp", "B2C_1_cashtrax_susi")))`)
> applied with `[Authorize(Policy = "B2CUser")]`. The event approach works and runs once per token, but
> policies are more declarative, testable, and reusable across endpoints.

---

<a id="p08-08-6-the-dev-vs-prod-auth-split-and-the-loaded-gun"></a>

## 08.6 The Dev vs Prod auth split — and the loaded gun

The single most security-sensitive line in the app is this branch at the top of the auth config:

```csharp
if (builder.Environment.IsDevelopment())
{
    // Fake auth for localhost (NO TOKEN REQUIRED)
    builder.Services.AddAuthentication("Dev")
        .AddScheme<AuthenticationSchemeOptions, DevAuthHandler>("Dev", null);
    builder.Services.AddAuthorization();
}
else
{
    // Real JWT auth (Production / APIM)  — §08.4
}
```

`DevAuthHandler` (defined at the bottom of `Program.cs`) **fabricates** a fully-formed identity out of thin
air — no token required:

```csharp
public class DevAuthHandler : AuthenticationHandler<AuthenticationSchemeOptions>
{
    protected override Task<AuthenticateResult> HandleAuthenticateAsync()
    {
        var developerId = Guid.NewGuid().ToString().Substring(0, 8);
        var claims = new[]
        {
            new Claim("sub", developerId),
            new Claim(ClaimTypes.Name, "Local Developer"),
            new Claim("scp", "user_impersonation"),          // satisfies the §08.5 scope check
            new Claim("tfp", "B2C_1_cashtrax_susi"),         // satisfies the §08.5 policy check
        };
        var identity  = new ClaimsIdentity(claims, "Dev");
        var principal = new ClaimsPrincipal(identity);
        return Task.FromResult(AuthenticateResult.Success(   // ALWAYS succeeds
            new AuthenticationTicket(principal, "Dev")));
    }
}
```

**Why it exists:** a developer running on `localhost` has no B2C token and no APIM in front. Without this,
every `[Authorize]` endpoint and the SignalR hub would 401, making local work impossible. The handler hands
back a synthetic user carrying exactly the claims the app checks, so the whole pipeline behaves as if a real
B2C user signed in.

**Why it's dangerous:** `HandleAuthenticateAsync` returns `Success` **unconditionally**. If this scheme ever
ran in production, the API would treat **every anonymous request as an authenticated user** — a total auth
bypass. The *only* thing standing between "dev convenience" and "open door" is `IsDevelopment()`, which keys
off the `ASPNETCORE_ENVIRONMENT` variable. The safety rule: **never let `ASPNETCORE_ENVIRONMENT=Development`
reach a deployed environment.** Treat that env var as a security control, not a convenience flag.

> Defense-in-depth improvements: compile the dev handler out of release builds with `#if DEBUG`, or assert
> `Debugger.IsAttached`/a loopback remote IP inside the handler, so a misconfigured environment can't silently
> open the gate.

---

<a id="p08-08-7-secrets-management-the-key-vault-bootstrap-and-its-paradox"></a>

## 08.7 Secrets management: the Key Vault bootstrap (and its paradox)

The app reads **no** secrets from `appsettings.json`. Instead, at the very top of `Program.cs`, *before* any
service is registered, it pulls **every** secret out of **Azure Key Vault** into an in-memory cache:

```csharp
var kvUrl = builder.Configuration["AzureKeyVault:KVURL"];

var credential = new ClientSecretCredential(
    builder.Configuration["AzureKeyVault:TenantId"],
    builder.Configuration["AzureKeyVault:ClientId"],
    builder.Configuration["AzureKeyVault:ClientSecret"]);   // ← the bootstrap paradox

var secretClient  = new SecretClient(new Uri(kvUrl), credential);
var secretService = new CashTrax.Recon.Core.SecretService();

// 1. enumerate every secret name in the vault
var secretNames = new List<string>();
await foreach (var p in secretClient.GetPropertiesOfSecretsAsync())
    secretNames.Add(p.Name);

// 2. fetch them all in parallel (Part 03: Select(async) + Task.WhenAll)
var secretTasks = secretNames.Select(async name =>
{
    KeyVaultSecret secret = await secretClient.GetSecretAsync(name);
    secretService.SetSecret(name, secret.Value);
});
await Task.WhenAll(secretTasks);

CashTrax.Recon.Core.Helpers.AzureHelper.Initialize(secretService);  // static helper gets the cache
builder.Services.AddSingleton(secretService);                       // and DI gets it too
```

[SecretService.cs](../../CashTrax.Recon/CashTrax.Recon.Core/SecretService.cs) is just a thread-safe
dictionary — a `lock`-guarded `Dictionary<string,string>` with `GetSecret`/`SetSecret`:

```csharp
public string GetSecret(string key)
{
    lock (_lock)
        if (_secrets.TryGetValue(key, out var value)) return value;
    throw new KeyNotFoundException($"Secret '{key}' not found in SecretService.");
}
```

Once loaded, the rest of the app reads secrets synchronously from memory — the DB connection string
(`GetSecret("CashTraxDB")`), the Service Bus connection (Part 07 §07.5), the JWT authority/issuer/audience
(§08.4), the Serilog blob connection (§08.8), and queue names. The static
[AzureHelper.cs](../../CashTrax.Recon/CashTrax.Recon.Core/Helpers/AzureHelper.cs) holds the same instance so
blob helpers can resolve container names without DI.

**Why Key Vault at all?** Secrets stay out of source control and config files; they can be rotated centrally;
access is audited; and different environments point at different vaults without code changes.

**The bootstrapping paradox — read this carefully.** To *authenticate to* Key Vault, the code uses a
`ClientSecretCredential` built from `ClientId` + `ClientSecret` pulled from **plain `builder.Configuration`**
(i.e. `appsettings`/env vars). So the credential that unlocks all the other secrets is **itself a secret
sitting in plain configuration**. You've protected N secrets with a key that isn't protected. The better
pattern is already half-written one line above:

```csharp
//var secretClient = new SecretClient(new Uri(kvUrl), new DefaultAzureCredential());
```

`DefaultAzureCredential` (or `ManagedIdentityCredential`) uses the **Managed Identity** of the Azure App
Service — Azure injects a token at runtime, so **there is no client secret anywhere**. That eliminates the
paradox entirely. The commented-out line is the correct destination; the `ClientSecretCredential` is the
shortcut. (Part 09 frames "Managed Identity over client secret" as a least-privilege design principle.)

Two smaller issues visible in `AzureHelper`: a secret key literally contains a trailing newline —
`GetSecret("ContainerURL\r\n")` — which is a copy-paste artifact that will mismatch the vault key; and the
`catch (Exception ex) { throw ex; }` blocks reset the stack trace (the Part 01/05 anti-pattern — use bare
`throw;`).

---

<a id="p08-08-8-cors-which-browsers-may-call-the-api"></a>

## 08.8 CORS — which browsers may call the API

**CORS** (Cross-Origin Resource Sharing) is a *browser* security model. By default a page served from
`https://cashtraxui...` may **not** make JavaScript calls to a different origin like
`https://cashtrax-recon...`. The browser enforces this; the *server* opts specific origins back in by sending
`Access-Control-Allow-*` headers. ASP.NET Core produces those headers from a named **policy**:

```csharp
builder.Services.AddCors(options =>
{
    options.AddPolicy(name: cashtraxuiOrigins, policy =>
    {
        var origins = configuration.GetSection("CashTraxUIUrls").Get<string[]>() ?? new[]
        {
            "http://localhost:8080", "http://localhost:8081",
            "https://cashtraxui.z13.web.core.windows.net"
        };
        policy.WithOrigins(origins)   // exact allow-list of SPA origins
              .AllowAnyHeader()
              .AllowAnyMethod()
              .AllowCredentials();    // CRITICAL for SignalR WebSocket connections
    });
});
```

The decisive detail is **`AllowCredentials()`**. SignalR's WebSocket handshake (Part 07 §07.12) sends cookies
/ credentials cross-origin, which requires this. But there's a hard browser rule:

> **`AllowCredentials()` is incompatible with `AllowAnyOrigin()` (the `*` wildcard).** When credentials are
> allowed, the server must echo back a **specific** origin, never `*`. That's exactly why this policy uses an
> explicit `WithOrigins(...)` allow-list. If you ever "simplify" it to `AllowAnyOrigin()`, the browser will
> reject every credentialed/SignalR call with a CORS error.

Ordering matters too: `app.UseCors(cashtraxuiOrigins)` must run **before** auth and endpoint mapping so the
preflight `OPTIONS` request and the `Access-Control-*` headers are applied to everything downstream (§08.9).

---

<a id="p08-08-9-the-pipeline-order-security-first"></a>

## 08.9 The pipeline order, security-first

Putting §08.2 and §08.8 together, here is the actual middleware order in `Program.cs` and *why* each step
sits where it does:

```csharp
app.UseSwagger();
app.UseSwaggerUI();
app.UseHttpsRedirection();          // 1. force TLS — upgrade http:// to https://
app.UseRouting();                   // 2. decide which endpoint matches
app.UseCors(cashtraxuiOrigins);     // 3. CORS headers / preflight (before auth)
app.UseAuthentication();            // 4. who are you?  (build ClaimsPrincipal)
app.UseAuthorization();             // 5. are you allowed?  (enforce [Authorize])
app.UseWebSockets();                // 6. enable WS upgrade (for SignalR)
app.MapHub<NotificationHub>("/client");  // 7. real-time hub endpoint
app.MapControllers();               // 8. REST endpoints
```

| If you move… | …it breaks because |
|---|---|
| `UseAuthorization` before `UseAuthentication` | nobody is identified yet → every `[Authorize]` 401s |
| `UseCors` after `UseAuthorization` | preflight `OPTIONS` (which carries no credentials) gets blocked before CORS can answer it |
| `UseRouting` after the endpoints | the framework hasn't matched a route, so auth can't see endpoint metadata like `[Authorize]` |
| `UseWebSockets` after `MapHub` | the WebSocket upgrade isn't enabled when the hub tries to accept it |

This is the "order *is* behavior" point from Part 04, seen through a security lens.

---

<a id="p08-08-10-authorize-on-controllers-and-the-hub"></a>

## 08.10 `[Authorize]` on controllers and the hub

With AuthN/AuthZ wired, **enforcement** is one attribute. Every protected controller — e.g.
[BreaksController.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Controllers/BreaksController.cs) — is decorated:

```csharp
[Authorize]
[Route("api/[controller]")]
[ApiController]
public class BreaksController : ControllerBase { … }
```

`[Authorize]` with no arguments means "any **authenticated** user." Because `UseAuthorization` runs in the
pipeline, an anonymous request to any action here is rejected with **401** before the action body runs. The
SignalR hub is protected the same way (Part 07 §07.11):

```csharp
[Authorize]
public class NotificationHub : Hub { … }
```

To open a specific endpoint to the public you'd add `[AllowAnonymous]` to that action (none here need it). To
require *more* than "logged in," you'd use `[Authorize(Policy = "…")]` or `[Authorize(Roles = "…")]`. The
default-deny posture (authorize the whole controller, open exceptions explicitly) is the safer convention,
and this codebase follows it.

---

<a id="p08-08-11-logging-observability-serilog-console-blob"></a>

## 08.11 Logging & observability — Serilog → Console + Blob

You cannot operate what you cannot see. This app uses **Serilog** for **structured logging** — logs are not
just strings, they're events with named properties you can later filter and query:

```csharp
Log.Logger = new LoggerConfiguration()
    .ReadFrom.Configuration(builder.Configuration)                 // levels/sinks from appsettings
    .MinimumLevel.Override("Microsoft.EntityFrameworkCore",
        Serilog.Events.LogEventLevel.Error)                        // silence EF's chatty SQL logs
    .Enrich.FromLogContext()                                       // attach contextual properties
    .WriteTo.Console()                                             // sink 1: stdout (container logs)
    .WriteTo.AzureBlobStorage(
        connectionString:     secretService.GetSecret("cTraxStorageAccountConString"),
        storageContainerName: secretService.GetSecret("ContainerName"),
        storageFileName:      $"Recon/Recon{DateTime.UtcNow:yyyy-MM-dd}.log",  // daily file
        period:               TimeSpan.FromSeconds(30))            // sink 2: Azure Blob, flush every 30s
    .CreateLogger();

builder.Services.AddSingleton<Serilog.ILogger>(Log.Logger);
builder.Host.UseSerilog();
```

Key ideas:

- **Sinks** are output destinations. Here, **Console** (so the container's stdout, hence Azure App Service /
  Docker log streams, captures everything) **and** **Azure Blob Storage** (a durable per-day file
  `Recon/Recon2026-06-22.log`, flushed every 30 s).
- **`MinimumLevel.Override(EF…, Error)`** — EF Core logs every SQL statement at Information; that's noise in
  production, so EF is throttled to `Error` while the app's own logs stay verbose.
- **`Enrich.FromLogContext()`** lets you push ambient properties (e.g. a correlation id) onto every log line
  within a scope.
- **Structured templates.** Throughout the code you'll see messages like the ones in
  [NotificationHub.cs](../../CashTrax.Recon/CashTrax.Recon.Services/Hubs/NotificationHub.cs):
  ```csharp
  _logger.LogInformation("Client connected: {ConnectionId}, User: {UserId}", connectionId, userId);
  ```
  `{ConnectionId}` and `{UserId}` are **named properties**, not string-format positions — the blob sink
  stores them as queryable fields, so you can later filter "all events for UserId=alice." Always prefer this
  over `$"Client connected: {connectionId}"` interpolation, which throws away the structure.

> **Pitfall — two logging stacks.** The `.csproj` references **both** Serilog *and* **log4net**
> (`log4net` + `Microsoft.Extensions.Logging.Log4Net.AspNetCore`). Serilog is the live, configured stack;
> log4net is legacy. Two logging frameworks means two configurations, two output formats, and confusion about
> "where do logs go?" Pick one (Serilog here) and remove the other.
>
> **Pitfall — blob storage secret name.** The blob connection string is pulled with
> `GetSecret("cTraxStorageAccountConString")`; note `AzureHelper` elsewhere reads `GetSecret("ContainerURL\r\n")`
> with a stray newline (§08.7). Inconsistent secret keys are a latent "secret not found" outage.

**What's missing (observability gaps for Part 09):** there are **no metrics**, **no distributed tracing**, and
**no correlation id** flowing across the API → Service Bus → worker → SignalR hops (Part 07). With logs alone
you can't answer "how long did recon #42 take across all stages?" The recommendation is **OpenTelemetry**
(traces + metrics + logs with a shared trace id) — developed in Part 09 §observability.

---

<a id="p08-08-12-centralized-error-handling-the-middleware-that-s-switched-off"></a>

## 08.12 Centralized error handling — the middleware that's switched off

When an action throws and nothing catches it, what does the client see? Ideally a **clean, uniform** error
body and the right status code — never a raw stack trace (which leaks internal types, paths, and SQL). This
app *has* exactly that component,
[ExceptionHandlingMiddleware.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Middleware/ExceptionHandlingMiddleware.cs)
— note the **class** is named `ExceptionMiddleware` even though the **file** is `ExceptionHandlingMiddleware.cs`:

```csharp
public class ExceptionMiddleware
{
    private readonly RequestDelegate _next;            // the next step in the pipeline (Part 04)

    public async Task InvokeAsync(HttpContext context)
    {
        try { await _next(context); }                  // run the rest of the pipeline…
        catch (Exception ex) { await HandleExceptionAsync(context, ex); }  // …catch anything that escapes
    }

    private async Task HandleExceptionAsync(HttpContext context, Exception ex)
    {
        _logger.LogError(ex, "An unhandled exception occurred … Request Path: {Path}", context.Request.Path);

        context.Response.ContentType = "application/json";
        var statusCode  = (int)HttpStatusCode.InternalServerError;
        var userMessage = "An unexpected error occurred. Please try again later.";
        var errorCode   = "CT-500";

        switch (ex)
        {
            case UnauthorizedAccessException _:
                statusCode  = (int)HttpStatusCode.Forbidden;
                userMessage = "You do not have permission to access this resource.";
                errorCode   = "CT-403";
                break;
        }

        context.Response.StatusCode = statusCode;
        var errorMessage = JsonSerializer.Serialize(new { Code = errorCode, Message = userMessage });
        await context.Response.WriteAsync(errorMessage);   // {"Code":"CT-500","Message":"…"}
    }
}
```

This is the textbook pattern: it sits at the **outermost** layer of the pipeline (so it wraps everything
downstream), **logs the real exception** server-side, **maps exception types to status codes**, and returns a
**sanitized** `{Code, Message}` body that never exposes internals. `UnauthorizedAccessException` → `403/CT-403`,
everything else → `500/CT-500`.

**But it is commented out.** In `Program.cs`:

```csharp
#region "custom logger"
//commented by arun: throwing exception
//app.UseMiddleware(typeof(ExceptionHandlingMiddleware));
#endregion
```

So right now it does **nothing**. The consequences:

- An unhandled exception falls through to ASP.NET Core's **default** developer/exception page, which — when
  detailed errors are on — can return **stack traces and internal details** to the client. That's an
  **information-disclosure** risk.
- Error responses are **inconsistent**: some endpoints return whatever the framework defaults to, with no
  `{Code, Message}` envelope, so the SPA can't reliably present errors.

This ties directly back to the **`throw ex;` anti-pattern** flagged in Parts 01/05 and visible in
`AzureHelper` (§08.7): even when an exception *is* caught, `throw ex;` resets the stack trace, so by the time
this middleware would log it, the original throw site is lost. The two fixes are independent and both needed:
(1) **re-enable the middleware** — uncomment the `UseMiddleware` line (registering it *before* `MapControllers`
so it wraps them); and (2) replace every `throw ex;` with bare `throw;` to preserve stack traces.

> The note `//commented by arun: throwing exception` suggests the middleware itself was throwing during a
> request — likely because writing to `context.Response` after the response had already started throws. The
> correct fix is to guard with `if (context.Response.HasStarted) throw;` before writing, **not** to disable
> centralized error handling entirely.

---

<a id="p08-08-13-other-cross-cutting-hardening-brief"></a>

## 08.13 Other cross-cutting hardening (brief)

- **HTTPS redirection.** `app.UseHttpsRedirection()` upgrades `http://` to `https://` so credentials and
  tokens never traverse plaintext. In production, terminate TLS at APIM/the load balancer and ideally add
  **HSTS** (`app.UseHsts()`), which isn't currently configured.
- **Security headers.** No middleware sets `X-Content-Type-Options`, `X-Frame-Options`/CSP, etc. For an API
  consumed by a SPA these matter less than for HTML, but `nosniff` and a strict CSP are cheap wins.
- **Input validation.** `[ApiController]` gives automatic model-state validation for bound models — but this
  API binds a **raw JSON string from the query string** and deserializes it by hand
  (`JsonConvert.DeserializeObject<ServerModels>(model)`, Part 04). That **bypasses** model validation and
  means untrusted JSON is parsed with whatever Newtonsoft defaults apply. Validate the deserialized object
  explicitly, cap its size, and be wary of type-name handling settings that could enable deserialization
  attacks.
- **Least privilege & rotation.** Prefer Managed Identity (§08.7), grant the app only the Key Vault/Storage/
  Service Bus permissions it needs, and rotate the storage/Service Bus keys on a schedule (Key Vault makes
  rotation a config change, not a redeploy).

---

<a id="p08-08-14-common-pitfalls"></a>

## 08.14 Common pitfalls

- **`DevAuthHandler` is a total auth bypass if `IsDevelopment()` is ever true in a deployed environment.** It
  returns `AuthenticateResult.Success` unconditionally with all required claims. Guard `ASPNETCORE_ENVIRONMENT`
  like a credential; compile the handler out of release builds (§08.6).
- **The Key Vault bootstrap paradox.** The client secret that unlocks the vault sits in plain configuration.
  Switch to `DefaultAzureCredential`/Managed Identity (the commented line) so there's no secret to leak (§08.7).
- **Centralized exception middleware is disabled.** Unhandled exceptions can leak stack traces and produce
  inconsistent error bodies. Re-enable it (guarding `Response.HasStarted`) and register it before
  `MapControllers` (§08.12).
- **`throw ex;` everywhere resets the stack trace.** Use bare `throw;`. This blinds the very logging the error
  middleware would do (§08.7, §08.12; Parts 01/05).
- **`AllowCredentials()` + `AllowAnyOrigin()` is forbidden by browsers** and would break SignalR. Keep the
  explicit `WithOrigins(...)` allow-list (§08.8).
- **CORS in the wrong pipeline position.** It must run before auth/endpoints or preflight `OPTIONS` requests
  get blocked (§08.9).
- **Two logging stacks (Serilog + log4net).** Consolidate on Serilog and drop log4net to avoid split/duplicate
  logs (§08.11).
- **Secret-key inconsistencies** like `GetSecret("ContainerURL\r\n")` (stray newline) are latent "secret not
  found" failures. Keep vault keys exact and centralized (§08.7).
- **Hand-deserialized query-string JSON bypasses model validation.** Validate the object after deserializing
  and constrain its size/shape (§08.13; Part 04).
- **No correlation id / tracing across the async hops.** Logs alone can't reconstruct a recon's lifecycle
  across API → queue → worker → SignalR. Add OpenTelemetry (§08.11; Part 09).

---

<a id="p08-08-15-check-yourself"></a>

## 08.15 Check yourself

1. Distinguish **authentication** from **authorization**, and explain why `UseAuthentication()` must come
   before `UseAuthorization()` in the pipeline.
2. A JWT is *signed, not encrypted*. What does each property buy you, and how does the server verify the
   signature without storing anything per user?
3. What do `ValidateIssuer` and `ValidateAudience` each prevent? Give a concrete attack each one stops.
4. What are the `scp` and `tfp` claims, and what does `OnTokenValidated` enforce about them in this app?
5. Explain precisely why `DevAuthHandler` is convenient locally but catastrophic if it ran in production.
   What single thing prevents that, and how would you harden it further?
6. Describe the Key Vault "bootstrapping paradox" in this code and the fix the commented-out line points to.
7. Why must this CORS policy use an explicit `WithOrigins(...)` list rather than `AllowAnyOrigin()`?
8. The exception-handling middleware exists but is commented out. Name two concrete consequences, and how does
   the `throw ex;` anti-pattern compound the problem?

<details><summary>Answers</summary>

1. **AuthN** establishes *who* the caller is (produces a `ClaimsPrincipal`); **AuthZ** decides *what* they may
   do (enforces `[Authorize]`). Authorization needs an identity to reason about, so authentication must run
   first — otherwise every authorized endpoint rejects everyone.
2. Signed-not-encrypted means anyone can **read** the claims but only the issuer can **produce/alter** a valid
   one. The API downloads B2C's **public** signing keys from the `Authority` metadata and verifies the RSA
   signature — no per-user state, so the token is self-contained and the API stays stateless.
3. `ValidateIssuer` rejects tokens minted by a **different** issuer/tenant; `ValidateAudience` rejects a valid
   token issued for a **different API** being replayed against this one.
4. `scp` = OAuth **scope** (the permission granted — must contain `user_impersonation`); `tfp` = the B2C
   **user-flow/policy** that issued the token (must equal `B2C_1_cashtrax_susi`, the sign-up/sign-in flow).
   `OnTokenValidated` calls `context.Fail(...)` if either is wrong.
5. It returns `AuthenticateResult.Success` **unconditionally** with all required claims, so every anonymous
   request becomes an authenticated user — a full auth bypass. Only `IsDevelopment()`
   (i.e. `ASPNETCORE_ENVIRONMENT`) gates it. Harden by compiling it out with `#if DEBUG`, asserting loopback/
   debugger, and never shipping `Development` to a deployed env.
6. To read secrets *from* Key Vault the code authenticates with a `ClientSecretCredential` whose `ClientSecret`
   lives in **plain configuration** — so the key protecting all secrets is itself an unprotected secret. The
   fix is `DefaultAzureCredential`/Managed Identity (the commented-out line), which needs no stored secret.
7. Because the policy uses `AllowCredentials()` (required for SignalR's credentialed WebSocket handshake), and
   browsers forbid combining credentials with the `*` wildcard — the server must echo a specific origin.
8. Any two: unhandled exceptions fall through to the default handler and can **leak stack traces/internal
   details**; error responses become **inconsistent** (no `{Code, Message}` envelope) so the SPA can't handle
   them uniformly; exceptions aren't centrally logged with the request path. `throw ex;` resets the stack
   trace, so even when caught the original throw site is lost — the middleware (if enabled) would log a
   truncated trace.
</details>

---

SignalR backplane problem, queues and idempotency, consistency, resilience, observability (correlation
IDs/OpenTelemetry), deployment via the Azure Pipelines, and a "what happens when volume 10×'s" scaling
narrative — all taught through this system.


---

<a id="part-09"></a>

# Part 09 — System Design Concepts (taught through OCM_RECON)

> Goal: step back from individual classes and learn the **transferable** principles you'd use to design *any*
> backend at scale — statelessness, horizontal scaling, queues and load-leveling, idempotency and delivery
> guarantees, consistency, caching, resilience, observability, and deployment — using `CashTrax.Recon` as the
> worked example. For each concept we **define it from first principles**, then show **how this system does (or
> should) embody it**, and we're honest about the gaps and frame them as "what you'd improve."

---

<a id="p09-09-1-how-to-read-this-part"></a>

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

<a id="p09-09-2-architecture-style-what-kind-of-system-is-this"></a>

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

<a id="p09-09-3-statelessness-horizontal-scaling"></a>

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

<a id="p09-09-4-asynchronous-processing-queues-load-leveling"></a>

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

<a id="p09-09-5-delivery-guarantees-idempotency"></a>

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

<a id="p09-09-6-data-consistency"></a>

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

<a id="p09-09-7-performance-efficiency"></a>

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

<a id="p09-09-8-resilience-reliability"></a>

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

<a id="p09-09-9-security-at-the-design-level"></a>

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

<a id="p09-09-10-observability"></a>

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

<a id="p09-09-11-deployment"></a>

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

<a id="p09-09-12-a-scaling-narrative-what-if-recon-volume-10-s"></a>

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

<a id="p09-09-13-common-pitfalls-design-level"></a>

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

<a id="p09-09-14-check-yourself"></a>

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

traces (a synchronous read and the asynchronous recon workflow), a "if you change X, what files do you touch"
guide, the consolidated glossary, a concept→file cheat sheet, and where to go next.


---

<a id="part-10"></a>

# Part 10 — Putting It All Together: End-to-End Walkthroughs & Glossary

> Goal: stop learning concepts in isolation and **trace real requests through the whole system**, file by
> file. We follow two flows end to end — a **synchronous read** (`GET /api/Breaks/GetCashBreaks`) and the
> **asynchronous reconciliation workflow** (HTTP → Service Bus → worker → SignalR) — then give you a
> "**if you change X, what files do you touch**" map, a consolidated **glossary**, a one-page **concept→file
> cheat sheet**, and a **where to go next** reading list. This is the capstone: after it you should be able to
> navigate and extend `CashTrax.Recon` confidently.

---

<a id="p10-10-1-how-to-read-a-flow"></a>

## 10.1 How to read a flow

Every request in this app crosses the **same four layers** in the same direction (Part 06):

```
   Api (controller)  ──►  Services (business logic)  ──►  Infrastructure (EF/repo)  ──►  Core (entities/DTOs)
        thin                  orchestration                   data access                  shapes & contracts
```

The trick to reading any feature is to find its **four files** — controller, service interface+impl,
repository, and the DTO it returns — and read them in that order. Flow A makes the pattern concrete.

---

<a id="p10-10-2-flow-a-synchronous-read-get-api-breaks-getcashbreaks"></a>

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

<a id="p10-10-3-flow-b-asynchronous-workflow-run-a-reconciliation"></a>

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

<a id="p10-10-4-the-responsemodel-envelope"></a>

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

<a id="p10-10-5-if-you-change-x-what-files-do-you-touch"></a>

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

<a id="p10-10-6-consolidated-glossary"></a>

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

<a id="p10-10-7-cheat-sheet-concept-file"></a>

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

<a id="p10-10-8-the-recurring-smells-one-place-to-remember-them"></a>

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

<a id="p10-10-9-where-to-go-next-official-docs"></a>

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

<a id="p10-10-10-check-yourself"></a>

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


---
