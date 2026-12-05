title: Installation
section: Server
path: index
---
CurseStone is server software for Minecraft: Pocket Edition. It is a single native program: there is no runtime to install and nothing to set up before you play.

## Download a release

Each [release](https://github.com/CurseStoneORG/CurseStone/releases) ships one ZIP archive per platform:

| Platform | Archive |
| --- | --- |
| Linux x86-64 | `CurseStone-<version>-linux-x86_64.zip` |
| Linux ARM64 | `CurseStone-<version>-linux-arm64.zip` |
| Android ARM64 (Termux) | `CurseStone-<version>-android-arm64.zip` |
| Windows x86-64 | `CurseStone-<version>-windows-x86_64.zip` |

Extract the archive into an empty folder. It holds the executable and a launcher script: `start.sh` on Linux and Android, `start.bat` on Windows. The Windows archive also carries a `.pdb` file with debug symbols.

## Run the server

On Linux and in Termux:

```
./start.sh
```

On Windows, run `start.bat`.

The launcher makes the binary executable if needed and starts it. When the server exits with an error, it starts it again after five seconds; press `Ctrl+C` during that wait to cancel. A clean exit, such as the `stop` command, ends the launcher.

## Build from source

You need CMake 3.20 or newer, a C++20 compiler (GCC 12 or newer, Clang or MSVC) and zlib. Lua 5.4 is bundled in `third_party/lua`.

```
git clone https://github.com/CurseStoneORG/CurseStone.git
cd CurseStone
cmake -B build -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
./build/CurseStone
```

`CMakePresets.json` defines the presets `linux-debug`, `linux-release` and `android-arm64`. Without CMake, `./build_local.sh` compiles the same sources with the same flags.

> The project version in `CMakeLists.txt` can be ahead of the latest release. Release archives are the supported way to run a stable build.
