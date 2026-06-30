# Part 04 — ASP.NET Core Web API: Hosting, Middleware, Controllers, Routing, DI

> Goal: understand how an HTTP request actually becomes a C# method call and a JSON response in this API —
> the host, the middleware pipeline, controllers and routing, model binding, and how Dependency Injection
> hands your controller everything it needs. Every concept is grounded in this project's real `Api` layer.

← Back: [Part 03 — Advanced C#](03-csharp-advanced.md) · Next: [Part 05 — EF Core Data Access](05-ef-core-data-access.md)

---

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

Next: **[Part 05 — EF Core Data Access](05-ef-core-data-access.md)** (generated from the prompt in
[PROMPTS-FOR-OTHER-AGENTS.md](PROMPTS-FOR-OTHER-AGENTS.md)).
