# Part 02 — .NET Platform, Runtime & Project System

> Goal: understand the platform the language runs on — what ".NET 10" means, how projects, assemblies,
> NuGet packages, and configuration fit together, and what actually happens when this API boots.

← Back: [Part 01 — C# Fundamentals](01-csharp-fundamentals.md) · Next: [Part 03 — Advanced C#](03-csharp-advanced.md)

---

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

Next: **[Part 03 — Advanced C#](03-csharp-advanced.md)** (generated from the prompt in
[PROMPTS-FOR-OTHER-AGENTS.md](PROMPTS-FOR-OTHER-AGENTS.md)).