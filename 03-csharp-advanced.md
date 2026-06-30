# Part 03 — Advanced C#: Generics, LINQ, async/await, Delegates, Nullable

> Goal: master the four language features that make this codebase tick — generics, delegates/LINQ,
> `async`/`await`, and nullable reference types — and learn to spot the real performance and correctness
> traps they hide in `CashTrax.Recon`.

← Back: [Part 02 — .NET Platform](02-dotnet-platform.md) · Next: [Part 04 — ASP.NET Core Web API](04-aspnet-core-web-api.md)

---

Part 01 gave you the language; Part 02 gave you the platform. This part covers the features that separate
"I can read C#" from "I can read *this* C#." Everything below is grounded in files you've already met —
[Repository.cs](../../CashTrax.Recon/CashTrax.Recon.Infrastructure/Repositories/Base/Repository.cs),
[IRepository.cs](../../CashTrax.Recon/CashTrax.Recon.Core/IRepositories/Base/IRepository.cs),
[Publisher.cs](../../CashTrax.Recon/CashTrax.Recon.Services/MQPubSub/Publisher.cs), and
[Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs) — plus a few new ones. Some of these
sections end by pointing at a genuine bug or anti-pattern in the repo; learning to see those is the point.

---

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

Next: **[Part 04 — ASP.NET Core Web API: Hosting, Middleware, Controllers, Routing, DI](04-aspnet-core-web-api.md)**.
