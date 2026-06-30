# Part 06 — Architecture & Design Patterns

> Goal: understand *how* `CashTrax.Recon` is structured — layered/Clean Architecture, the SOLID
> principles that justify it, the design patterns it uses, and the DTO + AutoMapper machinery that keeps
> the database shape from leaking to clients. Learn the rules **and** the judgement to know when this repo
> bends them.

← Back: [Part 05 — EF Core & Data Access](05-ef-core-data-access.md) · Next: [Part 07 — Messaging, Real-time & Background Work](07-messaging-realtime-background.md)

---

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

Next: **[Part 07 — Messaging, Real-time & Background Work](07-messaging-realtime-background.md)** (Service Bus
pub/sub, SignalR hubs, hosted services, and the `Channel<T>` plumbing this part kept forward-referencing).
