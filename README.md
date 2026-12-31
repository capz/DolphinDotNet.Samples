# DolphinDotNet Samples

Run commands from the repository root. These are independent NuGet consumers of [`DolphinDotNet.Sdk`](https://www.nuget.org/packages/DolphinDotNet.Sdk/) and [`DolphinDotNet.GameCube`](https://www.nuget.org/packages/DolphinDotNet.GameCube/). Both are pinned to `0.3.0` in `global.json` and `Directory.Build.props`. The `DolphinDotNet.Core` dependency is resolved transitively. No checkout of the compiler/runtime repository is required. All examples target .NET 8 for compilation. The GameCube runs generated native code, using only the supported AOT API subset.

Fox and ShaderDemo embed DNDM v3 packages and load them through the published SDK. Their READMEs describe how to regenerate and check those models.

The shared sample font uses a 64×36 IA4 mask (2.25 KiB). The IPL explorer
uses `Font.FromSystem()` and builds this fallback only if the firmware font
is unavailable. VideoMode and ControllerInput reuse the same Nunito glyph
mapping with a 128 KiB IA4 mask per application.

| Sample | Demonstrates | Setup / result |
| --- | --- | --- |
| [HelloGameCube](HelloGameCube/Program.cs) | `int Main`, `DebugOverlay.WriteLine`, integer arithmetic and standard `Int32.ToString` | Prints a greeting and 42, then shows the result screen |
| [ManagedGameCube](ManagedGameCube/Program.cs) | Cached controller snapshots, debug text and `ImmediateRenderer`; the scene belongs to `DemoScene`, not the framework | Rotating triangle; press Start on controller port 0 to exit |
| [VideoMode](VideoMode/README.md) | Live standard video modes, interlaced/progressive scan, and 4:3/16:9 rendering | D-pad edits, A applies/confirms, B or a 12-second timeout reverts, X restores 640x480i 4:3 |
| [ShaderDemo](ShaderDemo/README.md) | GPU TEV color ramp and two-stage toon shading, with a smooth reference | No assets or network; Start pauses, B exits, Z statistics |
| [HttpTexture](HttpTexture/README.md) | Download a PNG with `HttpClient`, decode in memory into tiled RGBA8 and display it | Internet-capable BBA; DHCP/DNS defaults, B exits |
| [AsyncNetworking](AsyncNetworking/Program.cs) | Standard `async Task<int> Main`, `HttpClient`, `Task.Run` and `ConfigureAwait(false)`; bounded Dolphin JSON parsing | Local DNS/HTTP fixture defaults; returns 0 when JSON `value` is 42, otherwise 1 |
| [ControllerInput](ControllerInput/README.md) | Live four-port input and hot-plug status; photographic indigo controller shell with masked 3D sticks, buttons and triggers | Follows the last active connected port; hold Start+Z for two seconds to exit |
| [HardwareDiagnostics](HardwareDiagnostics/Program.cs) | Safe/extended GameCube device scanning, presence status, physical reset button, controlled reboot | Controller 1 A scans, Start+X restarts, Start+Y requests menu |
| [DiscBrowser](DiscBrowser/README.md) | GC Loader SD mount, read-only GameCube ISO FST, original-game FST on DVD interface | GC Loader-compatible firmware or original DVD/ODE optional; skips unavailable devices |
| [StorageIntegrity](StorageIntegrity/README.md) | Opt-in SD write, fragmentation and recovery probe | Headless; requires an explicit arm file on a writable test SD volume |
| [Kart](Kart/README.md) | Original 3D island kart racer: drift boosts, gliding jump, items, three laps and two-player UDP peer discovery | Immediate offline play; optional LAN BBA with DHCP, UDP 28777 |
| [Fox](Fox/README.md) | Minimal polygon rail shooter: 3D flight, twin lasers, boost/brake, barrel rolls, shield rings and a boss | One controller; generated geometry/audio, no external assets |
| [GreenMen](GreenMen/README.md) | Space Invaders-style arcade game: marching pixel aliens, destructible bunkers, waves, three lives and synthesized sound | One controller; no external assets or storage required |
| [Snake](Snake/README.md) | Classic Snake with Continue/New Game title menu, checked native memory-card saves and two-minute autosave | GameCube memory card A or B recommended; works without card but cannot persist |
| [Pong](Pong/README.md) | Complete two-player Pong: controller input, delta-time physics, 2D rectangles, generated PCM8 sounds | Self-contained GameCube DOL; two controllers, no storage/asset files |
| [AudioDemo](AudioDemo/Program.cs) | AESND WAV effects and looping PCM music with async loading | Mount an SD device containing `audio/laser.wav` and `audio/theme.wav` (PCM WAV) |
| [IplResources](IplResources/README.md) | Original IPL font/textures, three startup scores, nineteen cues, continuous ambience and twelve source samples | Configured console IPL; L/R category, Up/down selects, A plays, B stops, X texture, Y ambience, Z stats, Start exits |
| [GoogleLogoAram](GoogleLogoAram/README.md) | Streamed HTTP to `AramStream` with standard `Stream.CopyToAsync`; partial-read-safe PNG signature verification | Run the PC relay and configure its LAN address; returns 0 on success, otherwise 1 |

## Shared controls

In GameCube samples other than ControllerInput, press **Z on controller 1 (port 0)** to toggle the
statistics panel, including its network and debugger status. Holding Z toggles
only once; release and press again to toggle back. In Dolphin, use the keyboard
or gamepad input mapped to the GameCube **Z button** in Controller Settings.
ManagedGameCube starts with statistics visible; the other samples start hidden.

ControllerInput reserves **Z and Start** for input visualization and disables the
shared sample controls. Hold **Start+Z for two seconds** on the selected controller
to exit. Release both buttons after connecting before using this gesture, so
connecting with buttons held cannot accidentally close the sample.

When another sample's managed Main finishes, the native launcher keeps its result
screen open: Z still toggles statistics and **Start** exits. Async demos reach
this screen after their operation completes or fails. Games retain their existing
controls during play. The shared `Directory.Build.props` enables this
behavior with `DndSampleControls`; set it to `false` to restore immediate exit.
Applications outside `samples` keep their existing input and exit behavior.

## Build a GameCube DOL

Every sample has a solution named after its directory, such as
[Snake/Snake.sln](Snake/Snake.sln) or [Pong/Pong.sln](Pong/Pong.sln).
Install .NET 8, Dolphin, and Docker with Linux containers, or a native
Linux/macOS devkitPPC/libogc2 toolchain; see [IDE setup](https://github.com/capz/DolphinDotNet/blob/main/docs/ide-workflow.md).

- **Visual Studio:** open the sample's `.sln`, select its executable as the
  startup project, choose **Dolphin Play**, and press **Ctrl+F5**.
- **Rider:** install DolphinDotNet plugin **0.4.0 or later**, open the sample's `.sln`, select
  **Run in emulator**, and click **Run**.

Choose any sample directory name from the table for the CLI:

```sh
sample=ManagedGameCube
dotnet build "$sample/$sample.sln" -c Release
dotnet run --project "$sample" -c Release --no-build
```

Build produces `<sample>/bin/Release/net8.0/<sample>.dol` and the
matching `.elf`. Every real build regenerates and fully rebuilds native code.
Omit `--no-build` to build and launch in one command. Each sample preserves its
own Dolphin settings in `obj/dolphin-user/`. Configure controllers, storage and
networking as required by the table above; building does not provision external
assets or network services.

## Debug builds and Rider attach

Every sample includes the same three automatic Rider launch configurations. See [Rider upload and debugging](docs/rider-launching.md)
for receiver setup, USB Gecko build settings and choosing your local target.

All samples use the shared DolphinDotNet SDK and compiler. Debug builds preserve
Portable PDB locals and publish the source/address maps Rider needs by default;
Release builds retain their normal optimization policy. Sample projects follow
those shared defaults instead of forcing optimization in Debug.

From the repository root, substitute any sample name from the table:

```powershell
dotnet build Snake/Snake.sln -c Debug
python scripts/validate_sample_build.py samples/Snake
```

The validator checks the DOL, PowerPC ELF, launcher, LF-only bundled shell script,
matching map hashes and verified breakpoint addresses in the sample's own
`Program.cs`. A successful build must produce these files together:

```text
<sample>/bin/Debug/net8.0/<sample>.dol
<sample>/bin/Debug/net8.0/<sample>.elf
<sample>/bin/Debug/net8.0/<sample>.dnd-debug.json
<sample>/bin/Debug/net8.0/<sample>.dnd-addresses.json
```

In Rider, install DolphinDotNet plugin **0.4.0 or later** and open the sample's
solution. Choose **Run in emulator**, **Debug on emulator**, or **Debug on target**.
The plugin builds the sample, starts or uploads it, and attaches automatically for
debug actions. Set breakpoints before starting; execution continues after they
are installed. Emulator debugging always uses local Dolphin. Hardware debugging
uses the first saved target. See [Rider launch setup](docs/rider-launching.md).

To build and validate every sample in PowerShell:

```powershell
Get-ChildItem */*.sln | ForEach-Object {
    dotnet build $_.FullName -c Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $($_.Name)" }
}
python scripts/validate_sample_build.py
```

Run this validation locally after native sample builds. Windows/macOS CI builds
the managed sample solutions and verifies their SDK imports, launch targets and
evaluated Debug/Release settings; it does not build native DOLs or boot Dolphin.

The shared build fixes apply to every sample: Windows selects `docker.exe`, native
cleanup handles read-only Git metadata and retains ownership on failure, emitted
Bash scripts use LF, and full Windows PDB filenames survive native address mapping.
See [build troubleshooting](https://github.com/capz/DolphinDotNet/blob/main/docs/ide-workflow.md) for restore errors and recovery
from partial directories left by older drivers. Keep `obj/project.assets.json`
when removing a partial `obj/Debug/net8.0/native` directory. `dotnet build` restores
packages automatically. `DndDebugSymbols=false` is an explicit opt-out from maps.

This verifies compilation and debugger artifacts. Each sample still needs the
controllers, storage, assets or services listed above; interactive Rider and
physical console acceptance remain separate checks.

## Required native AOT builds

The [CI workflow](.github/workflows/samples.yml) validates all **18 sample projects** in independent NuGet-only builds. The native matrix additionally:

1. Builds the managed .NET assembly and invokes the **published SDK's own `tools/compiler/DolphinDotNet.Compiler.dll --aot`** to emit and check native C.
2. Uses the NuGet SDK's native build target (`DndBuildNative=true`, `DndBuildBackend=Docker`) to produce a linked GameCube `.dol` and PowerPC `.elf`.
3. Verifies both outputs and uploads them as CI artifacts.

ControllerInput has a dedicated native lane that boots its newly built DOL in
Dolphin, exercises controller inputs and connection changes, and captures PNGs
and an MP4. The `controller-input-native-review` artifact includes the matching
DOL/ELF, input report and capture provenance; failed runs retain their logs.
This verifies emulated input and presentation, with physical controller behavior
remaining a separate hardware check.

A source checkout of the framework compiler is neither referenced nor used. For a local, complete native AOT build:

```sh
dotnet build Pong/Pong.csproj -c Release -p:DndBuildBackend=Docker
```

For a fast **managed-only** edit/build, explicitly pass `-p:DndBuildNative=false`; that alone does **not** prove GameCube AOT compatibility. SDK and API versions are pinned in `global.json` and `Directory.Build.props`. Running in Dolphin or on hardware is a separate verification step.

## Package-based builds

The repository uses a versioned MSBuild SDK from NuGet and has **no** local source-project references. From its root:

```sh
dotnet restore Pong/Pong.sln
dotnet build Pong/Pong.sln -c Release
dotnet build Fox/Fox.sln -c Debug
```

The first build restores the SDK/runtime packages, runs the managed C# compiler and builds the GameCube `.dol` with Docker or devkitPPC. CI compiles each sample using the compiler bundled in the published NuGet SDK and builds complete GameCube DOL/ELF binaries with the Docker-backed toolchain.

To inspect the generated application without building a DOL, use `dotnet build Pong/Pong.sln -p:DndBuildNative=false`. When upgrading, update `global.json`, `DndPackageVersion` in both `Directory.Build.props` files and the version check in `ci/validate_samples.py`.

For SDK and native toolchain documentation, see [NuGet SDK](https://github.com/capz/DolphinDotNet/blob/main/docs/nuget-sdk.md) and [standalone builds](https://github.com/capz/DolphinDotNet/blob/main/docs/standalone-native-builds.md).

## Async and platform APIs

The native bootstrap starts the service thread and joins it on exit. Applications
use ordinary awaits; no `Scheduler.Pump` or `NetworkRuntime.Pump` calls are needed.
Default pending awaits capture the current executor. `Task.Run` uses the background
executor and `ConfigureAwait(false)` opts out of capturing the application executor.
Managed execution remains serialized. Keep graphics/input work on the application
executor; see the [async runtime contract](https://github.com/capz/DolphinDotNet/blob/main/docs/async-runtime.md).

Platform operations still need explicit initialization: networking samples await
`NetworkRuntime.StartAsync`, and the ARAM sample initializes `Aram`. Resource owners
use `using` and networking stops in `finally`.

These focused examples do not cover every feature. Models, animation, scene
transforms, cameras and ARAM residency use the separate
[model API](https://github.com/capz/DolphinDotNet/blob/main/docs/model-assets-runtime.md); the triangle intentionally uses
immediate rendering without an external model asset. ManagedGameCube enables the
[performance overlay](https://github.com/capz/DolphinDotNet/blob/main/docs/debug-overlay.md) and displays
`csharp with dolphin dotnet` above the scene.
Consult the [API inventory](https://github.com/capz/DolphinDotNet/blob/main/docs/dotnet-standard-status.md) before adding desktop
.NET APIs: TLS, `ValueTask` and `System.Text.Json` are not supported.

## Networking setup and checks

AsyncNetworking defaults match `tests/network_fixtures.py`: DNS on loopback port
15353 and `http://config.test:18081/json`. For hardware, change `ConfigUrl`,
`DnsPort` (usually 53) and `DnsServers` to reachable LAN services. Loopback on a
console does not refer to the development PC. HTTP currently has no TLS support.

CI compiles all samples. It checks HelloGameCube's AOT output,
records ManagedGameCube's complete frame and Start-button exit through a host
backend, and executes AsyncNetworking against the DNS/HTTP fixture with normal
and stressed GC. AudioDemo is compiled through AOT; GoogleLogoAram is compiled through AOT; its live relay and console
network/ARAM operation need hardware testing.

## Sample regression tests

The sample-specific host tests from the original [DolphinDotNet repository](https://github.com/capz/DolphinDotNet) now live under [tests](tests).
They cover gameplay and generated audio for Pong, Snake (including saves and card hotplug), Fox,
GreenMen and Kart; Kart input/items/networking; DiscBrowser navigation; and shared
network-download and memory-card-record helpers. The tests compile the corresponding
sample source files directly and, where necessary, resolve `DolphinDotNet.Core`
or `DolphinDotNet.GameCube` from the same pinned NuGet release.

Run all sample behavior tests without the GameCube toolchain:

```sh
python3 ci/validate_sample_tests.py
for project in tests/*/*.csproj; do dotnet run --project "$project" -c Release || exit 1; done
```

CI executes the CLR-compatible host suites, including ControllerInput's production
port-selection and exit-gesture logic, and verifies that the two AOT-native
Kart input/networking harnesses compile against the published package. The full Kart
native-input and UDP fixtures must be run through the DolphinDotNet toolchain's
emulator/host harness, since the published GameCube package rejects native
intrinsics when executed under the desktop CLR.

CI runs these tests separately from the eighteen managed sample builds.
Compiler runtime, native GX, PowerPC, and emulator integration tests remain
in the [DolphinDotNet runtime repository](https://github.com/capz/DolphinDotNet),
where their internal native sources and fixtures are maintained.
