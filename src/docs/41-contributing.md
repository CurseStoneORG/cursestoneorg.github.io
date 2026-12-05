title: Contributing
section: Project
path: project/contributing
---
Contributions should improve the functionality, reliability, maintainability or quality of the server. Keep them focused, technically justified and consistent with the existing conventions. For substantial changes, discuss the approach in an issue first.

## Ways to contribute

- Report bugs with clear reproduction steps.
- Fix bugs and implement missing functionality.
- Improve performance, stability and resource efficiency.
- Refactor when there is a clear technical benefit.
- Improve existing tests and verification coverage.

## Set up

1. Fork the repository and clone your fork.
2. Install CMake 3.20 or newer, a C++20 compiler (GCC 12 or newer, Clang or MSVC) and zlib.
3. Build in debug mode:

```
cmake -B build -G Ninja -DCMAKE_BUILD_TYPE=Debug
cmake --build build --parallel
./build/CurseStone
```

4. Create a branch for your work, for example `fix/short-description`.

## Where things go

| You are adding | Put it in |
| --- | --- |
| A block | `src/block/` |
| An item or enchantment | `src/item/` |
| A block entity | `src/tile/` |
| A built-in command | `src/command/defaults/`, then register it in `src/command/Defaults.cpp` |
| A packet | `src/network/protocol/` |
| Terrain, biome, noise or populator logic | `src/world/generator/` |
| A world storage format | `src/world/format/` |
| An event | `src/event/` |
| A Lua or native plugin API surface | `src/plugin/` |

## Public plugin API

The headers in `include/cursestone/` are the public API that native plugins compile against, and the ABI hash is computed from them and from the `src/` headers. Any header change, even a comment, moves the hash and makes plugins built with the previous SDK refuse to load with `E1010`.

- Keep the public headers stable and backward compatible.
- Do not change them to make an internal fix easier. Solve it in `src/*.cpp` first.
- When a change is unavoidable, explain why an internal change is not enough, keep it minimal, preserve existing signatures, update the documentation and examples, and state the ABI implications in the commit and the pull request.
- Test every change against the portable SDK builders, `sdk/build.sh` and `sdk/build.ps1`.

## Protocol

Preserve existing protocol formats and serialization unless the task requires a protocol change. Verify protocol assumptions against the current implementation, and never introduce protocol changes as a side effect of an unrelated fix.

## Comments and documentation

- Write comments and documentation in American English: concise, technically accurate and without invented behavior.
- Public and protected classes, functions, enumerations and macros get Doxygen comments with `@brief`, `@param`, `@return`, `@note` and `@warning` where they apply.
- Do not add debugging diaries or decorative separators.
- Generate the API documentation with `doxygen Doxyfile`. The output goes to `build/docs/html/`.

## Test your change

Before opening a pull request, check that:

- the project builds from a clean directory with no new warnings,
- the server starts, accepts a client and shuts down cleanly with `/stop`,
- the behavior you changed works in game.

For performance problems or disconnects, `/workbench start` followed by `/workbench report` gives you TPS, tick timing, packet logs and RakNet counters for the pull request.

## Commits and pull requests

- One logical change per commit. Write the subject in the imperative mood, up to about 72 characters, and use the body to explain why.
- Keep each pull request on a single topic and describe what changed, why and how you tested it.
- Call out anything that changes the wire protocol, the world format or the configuration files.
- Link the related issue, and answer review comments with new commits.

## Report a bug

Open an [issue](https://github.com/CurseStoneORG/CurseStone/issues) with:

- the version from `/version` and your platform,
- exact steps to reproduce the problem,
- what you expected and what happened instead,
- the relevant log output,
- a `/workbench report` for performance problems or disconnects,
- the crash dump, if the server crashed.

Report security problems privately to the maintainers, not in a public issue.

## License

CurseStone is licensed under LGPL-3.0-or-later. A contribution is released under the same license.
