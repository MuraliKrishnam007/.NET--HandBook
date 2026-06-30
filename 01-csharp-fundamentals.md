# Part 01 — C# Language Fundamentals

> Goal: understand the C# language well enough to read any file in this project with confidence.
> We start from absolute zero and ground every concept in real code from `CashTrax.Recon`.

← Back to [Learning Path](00-LEARNING-PATH.md) · Next: [Part 02 — .NET Platform](02-dotnet-platform.md)

---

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

Next: **[Part 02 — .NET Platform, Runtime & Project System](02-dotnet-platform.md)**.