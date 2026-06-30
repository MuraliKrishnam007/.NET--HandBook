# Part 05 — Entity Framework Core & Data Access

> Goal: understand how this project talks to its SQL Server database — what an ORM is, how the
> `CashTraxContext` and its `DbSet<T>`s map C# objects to tables, how change tracking and `SaveChanges`
> work, and how the generic `Repository<T>` wraps it all. We ground every idea in the real (and
> sometimes flawed) data-access code of `CashTrax.Recon`.

← Back: [Part 04 — ASP.NET Core Web API](04-aspnet-core-web-api.md) · Next: [Part 06 — Architecture & Patterns](06-architecture-and-patterns.md)

---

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

Next: **[Part 06 — Architecture & Patterns](06-architecture-and-patterns.md)** (generated from the prompt in
[PROMPTS-FOR-OTHER-AGENTS.md](PROMPTS-FOR-OTHER-AGENTS.md)).
