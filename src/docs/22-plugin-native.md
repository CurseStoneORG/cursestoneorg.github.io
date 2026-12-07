title: Native plugins
section: Plugins
path: native/index
---
A native plugin is a C++20 shared library. It subclasses `cs::Plugin`, overrides the hooks it needs and stamps itself with the `CS_PLUGIN` macro. It is built with the portable SDK: one folder, one command, and no CMake.

## Minimal plugin

```cpp
#include "cursestone/Plugin.h"

class MyPlugin : public cs::Plugin {
  public:
    bool onEnable() override {
        getLogger().info("hello!");
        return true;
    }

    void onDisable() override {}
};

CS_PLUGIN(MyPlugin, "MyPlugin", "1.0.0", "You")
```

The hooks are `onLoad`, `onEnable` and `onDisable`. `CS_PLUGIN` takes the class, the name, the version and the author. The full lifecycle and every accessor are on [Native API: plugin](@native-plugin-api); the server facade is on [Native API: server](@native-server-api), the registries on [Native API: registries](@native-registries), the listener API on [Native API: events](@native-events) and the plain-C path on [Native API: C ABI](@native-c-api).

## Build

Copy the SDK folder anywhere and run its builder:

| Platform | Command | Output |
| --- | --- | --- |
| Linux, macOS, Termux | `sh build.sh MyPlugin.cpp` | `MyPlugin.so` |
| Windows (MSVC) | `build.bat MyPlugin.cpp` | `MyPlugin.dll` |

Options:

- `-o Name` names the output file.
- `CXX=` overrides the compiler on Linux, macOS and Termux.
- `-Lib path\cursestone-sdk.lib` overrides the Windows import library location.

Several sources compile in one call: `sh build.sh A.cpp B.cpp -o Combined`. Then drop the binary into the server's `plugins/` folder, with no manifest.

## What the builders do

- They compile as C++20 with the SDK include directories.
- On Linux they build a position-independent shared library with hidden visibility and never link against the server: the server executable provides the API when the plugin is loaded. A split distribution loads `libcursestone-sdk.so.1` globally before any plugin loads.
- On Windows they build a Release DLL (`/MD` runtime) against the import library `lib/cursestone-sdk.lib`. The import library ships in the SDK folder and next to the server executable; cl.exe comes from the PATH or is located through vswhere, so the builder runs from any prompt.

## Get the SDK

- It ships in every `CurseStone-SDK-<platform>` release artifact.
- From a source checkout, run `cmake -B build && cmake --build build --target portable-sdk`. The SDK lands in `build/portable-sdk/`.
- Or install it: `cmake --install build --prefix MySdk` places the same file set in the prefix.

## Platforms and compatibility

Build the plugin on the platform it will run on: a `.so` on Linux, a `.dll` with MSVC, and for Android use the NDK clang++ from Termux:

```
CXX=$TOOLCHAIN/bin/aarch64-linux-android24-clang++ sh build.sh MyPlugin.cpp
```

A plugin that does not match the server is refused at load time instead of crashing the process:

| Code | Cause |
| --- | --- |
| `E1002` | The plugin was built for a different plugin API version. Rebuild it with the SDK of the server version. |
| `E1008` | The file is not a CurseStone plugin: it exports neither the SDK entry symbols nor the C API entry point. |

The API version claim travels in the descriptor the `CS_PLUGIN` macro stamps. The server compares it with semantic-versioning rules: the major must match the server and the minor must not be newer, and a descriptor without a claim counts as built against the running server.

## Examples

The SDK ships three examples in `sdk/examples/`: `Hello.cpp`, `FloatingText.cpp` and `PluginNpc.cpp`.
