# Part 08 — Security, Configuration & Cross-cutting Concerns

> Goal: understand the concerns that cut *across* every request in `CashTrax.Recon` — who you are
> (**authentication**), what you're allowed to do (**authorization**), where secrets come from (**Azure
> Key Vault**), which browsers may call the API (**CORS**), how the app records what happened (**Serilog →
> Blob logging**), and how failures are (or aren't) turned into clean HTTP responses (**centralized error
> handling**). Every concept is grounded in the real auth block, Key Vault bootstrap, and middleware in
> [Program.cs](../../CashTrax.Recon/CashTrax.Recon.Api/Program.cs).

← Back: [Part 07 — Messaging, Real-time & Background Processing](07-messaging-realtime-background.md) · Next: [Part 09 — System Design Concepts](09-system-design.md)

---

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

Next: **[Part 09 — System Design Concepts](09-system-design.md)** — statelessness and horizontal scaling, the
SignalR backplane problem, queues and idempotency, consistency, resilience, observability (correlation
IDs/OpenTelemetry), deployment via the Azure Pipelines, and a "what happens when volume 10×'s" scaling
narrative — all taught through this system.
