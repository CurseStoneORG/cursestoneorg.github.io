title: Architecture
section: Project
path: project/architecture
---
CurseStone is a cross-platform Minecraft: Pocket Edition server written primarily in C++. Third-party code is kept apart in `third_party/`, which bundles Lua 5.4. Everything else lives in the `cursestone` namespace.

## Repository layout

| Path | Contents |
| --- | --- |
| `src/` | The server sources. |
| `include/cursestone/` | The public plugin API headers, the facades that native plugins compile against. |
| `sdk/` | The portable SDK builders and examples for native plugins. |
| `cmake/` | CMake modules for Android and Windows, and the Lua binding generator. |
| `third_party/lua/` | The bundled Lua 5.4. |
| `changelogs/` | Release notes in English and Spanish. |
| `Doxyfile` | Configuration of the API documentation. |
| `build_local.sh` | Build without CMake. |
| `start.sh`, `start.bat` | Launchers that restart the server after a crash. |

## Source layout

| Folder | Role |
| --- | --- |
| `block/`, `item/`, `tile/` | Blocks, items and block entities such as chests, furnaces and signs. |
| `entity/`, `player/`, `inventory/` | Entities, players and inventories. |
| `world/` | Worlds, generators, chunk storage formats, the light engine, sounds and loot. |
| `network/` | The RakLib interface, sessions and protocol packets. |
| `nbt/` | The NBT tag classes. |
| `command/` | The command map and the built-in commands. |
| `event/` | The event system and every event class. |
| `plugin/` | The plugin manager, the Lua and SDK backends and the API descriptor. |
| `scheduler/` | Scheduling of delayed and repeating tasks. |
| `permission/` | Permission nodes and operators. |
| `physics/`, `redstone/`, `math/` | Movement physics, redstone and the math types. |
| `wizard/` | The first-run setup wizard. |
| `workbench/`, `diagnostics/` | The diagnostics tools and the diagnostic engine. |
| `logger/`, `utils/` | Logging, configuration and shared helpers. |

## One API for two languages

The plugin API is described once, in `src/plugin/api/Descriptor.h`. At build time a generator turns that description into the Lua bindings and the API documentation, and the native SDK reads the same surface. A member that disappears from the server breaks the build instead of a plugin.

## Monolithic build

The Linux and Android archives ship one binary. The whole core is linked inside `CurseStone`, and plugins resolve their SDK symbols against the executable when they load. The CMake option `CURSESTONE_MONOLITHIC` selects this layout.

## Conventions

- Types are `PascalCase`, methods are `camelCase`, data members end with `_`, and protocol constants are `UPPER_SNAKE`.
- Keep server code in the `cursestone` namespace and its sub-namespaces.
- Follow the existing error-handling practice. Do not introduce exceptions unless the architecture calls for it.
- Keep headers self-contained, with include guards and forward declarations.
- Respect the threading rules: game state is only touched as the established synchronization allows, and asynchronous work goes through the existing scheduling abstractions.
- Isolate platform-specific code behind abstractions and build configuration.
- Register blocks, items, commands, packets and events through the existing registration mechanisms.
