# OCM_RECON — Complete Learning Path

> A from-scratch teaching curriculum for **C#**, **.NET**, and **system design**, taught
> *through the real code of this project* (`CashTrax.Recon`). Every concept is explained from
> first principles and then pointed at the exact file in this repo where it actually lives, so
> you learn the idea and immediately see it working in production code.

---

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
| 00 | [00-LEARNING-PATH.md](00-LEARNING-PATH.md) | This index + concept→code map | ✅ Written |
| 01 | [01-csharp-fundamentals.md](01-csharp-fundamentals.md) | C# language fundamentals | ✅ Written |
| 02 | [02-dotnet-platform.md](02-dotnet-platform.md) | .NET platform, runtime, project system | ✅ Written |
| 03 | [03-csharp-advanced.md](03-csharp-advanced.md) | Generics, LINQ, async/await, delegates, nullable | ✅ Written |
| 04 | [04-aspnet-core-web-api.md](04-aspnet-core-web-api.md) | Hosting, middleware, controllers, routing, DI | ✅ Written |
| 05 | [05-ef-core-data-access.md](05-ef-core-data-access.md) | EF Core, DbContext, repository pattern, tracking | ✅ Written |
| 06 | [06-architecture-and-patterns.md](06-architecture-and-patterns.md) | Layered/Clean architecture, SOLID, DTO/Mapper | ✅ Written |
| 07 | [07-messaging-realtime-background.md](07-messaging-realtime-background.md) | Service Bus pub/sub, SignalR, hosted services, channels | ✅ Written |
| 08 | [08-security-config-crosscutting.md](08-security-config-crosscutting.md) | JWT/B2C, Key Vault, CORS, logging, error handling | ✅ Written |
| 09 | [09-system-design.md](09-system-design.md) | Scalability, statelessness, queues, consistency, observability | ✅ Written |
| 10 | [10-end-to-end-walkthroughs.md](10-end-to-end-walkthroughs.md) | Full request + workflow traces, glossary | ✅ Written |

> The prompts to generate parts 03–10 are in [`PROMPTS-FOR-OTHER-AGENTS.md`](PROMPTS-FOR-OTHER-AGENTS.md).
> Hand each prompt to an agent (or do them yourself one at a time). Mark the status ✅ as each is done.

---

## 1. What is this project? (the 60-second mental model)

`CashTrax.Recon` is a **cash & custody reconciliation API**. "Reconciliation" means: take two (or more)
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

## 2. The solution at a glance (the layers)

The solution lives in [CashTrax.Recon/](../../CashTrax.Recon/) and is split into **projects (assemblies)**,
each a layer with one job. This is **layered / Clean Architecture** (taught fully in Part 6):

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

        CashTrax.FileInterface.Infrastructure ← file ingest/SFTP support
```

**The golden rule of this architecture:** dependencies point *inward*. `Core` knows about nobody.
`Infrastructure` and `Services` depend on `Core`'s interfaces. `Api` depends on `Services` and
`Infrastructure` only to *wire them together* at startup. This is why the business logic can be tested
and changed without touching the database or the web framework. (Full treatment in Part 6.)

---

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

Continue to **[Part 01 — C# Language Fundamentals](01-csharp-fundamentals.md)**.