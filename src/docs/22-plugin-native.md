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

The hooks are `onLoad`, `onEnable` and `onDisable`. `CS_PLUGIN` takes the class, the name, the version and the author.

## Build

Copy the SDK folder anywhere and run its builder:

| Platform | Command | Output |
| --- | --- | --- |
| Linux, macOS, Termux | `sh build.sh MyPlugin.cpp` | `MyPlugin.so` |
| Windows (MSVC) | `build.bat MyPlugin.cpp` | `MyPlugin.dll` |

Options:

- `-o Name` names the output file.
- `--hash` (`-Hash` on Windows) prints the ABI hash of the SDK folder.
- `CXX=` overrides the compiler on Linux and Termux.

Then drop the binary into the server's `plugins/` folder, with no manifest.

## What the builders do

- They compile as C++20 with the SDK include directories.
- They stamp the plugin with the ABI hash, an MD5 over the sorted public headers.
- On Linux they build a position-independent shared library with hidden visibility and never link against the server: the server executable provides the API when the plugin is loaded.
- On Windows they build a Release DLL against the import library `lib/cursestone-sdk.lib`.

## Get the SDK

- It ships in every `CurseStone-SDK-<platform>` release artifact.
- From a source checkout, run `cmake -B build && cmake --build build --target portable-sdk`. The SDK lands in `build/portable-sdk/`.

## Platforms and compatibility

Build the plugin on the platform it will run on: a `.so` on Linux, a `.dll` with MSVC, and for Android use the NDK clang++ from Termux:

```
CXX=$TOOLCHAIN/bin/aarch64-linux-android24-clang++ sh build.sh MyPlugin.cpp
```

A plugin that does not match the server is refused at load time instead of crashing the process:

| Code | Cause |
| --- | --- |
| `E1010` | The plugin was built against headers that differ from the server's. Rebuild it with the SDK of the server version. |
| `E1011` | On Windows, the plugin was not built in Release with the `/MD` runtime. |

## Examples

The SDK ships three examples in `sdk/examples/`: `Hello.cpp`, `FloatingText.cpp` and `PluginNpc.cpp`.
