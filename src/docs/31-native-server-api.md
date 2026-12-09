title: Native API: server
section: Plugins
path: native/server-api
---
`cs::Plugin::getServer()` hands out the `cs::Server` facade, declared in `cursestone/Server.h`. Every accessor returns the real core object: managers, worlds and players are live pointers, not copies and not string-keyed stand-ins. All of it is main-thread only, which the plugin hooks already guarantee, and world pointers are borrowed: they die with the world.

## Managers

| Member | Description |
| --- | --- |
| `getPluginManager()` | Finds and lists plugins, reloads them. |
| `getScheduler()` | The main-thread server scheduler. |
| `getCommandMap()` | Registers, overrides and dispatches commands. |
| `getEventManager()` | The server-wide event bus, see [Native API: events](@native-events). |

## Worlds

| Member | Description |
| --- | --- |
| `getDefaultWorld()` | The spawn world, or `nullptr` before boot completes. |
| `getWorlds()` | Borrowed pointers to every loaded world. |
| `getWorld(name)` | The loaded world with that name, or `nullptr`. |
| `loadWorld(name, generator, seed)` | Loads or creates a world and registers it in the manifest so it reloads after restarts. Returns the world pointer, or `nullptr` on failure. |
| `unloadWorld(name)` | Unloads a world; the players inside move to the default one. `false` on failure. |

## Players

| Member | Description |
| --- | --- |
| `getPlayer(name)` | The online player with that exact name, or `nullptr`. |
| `getOnlinePlayers()` | Snapshot of every online player. |
| `getSkin(name)` | The skin pair copied out of the player's own storage: the skin id and the raw RGBA bytes, both by value so the result outlives the call. Both strings empty when no online player answers to the name. |

The facade hands out the real `cursestone::Player`: `getAddress()`, `port()`, `getPing()` and `getUniqueId()` read the login data and the session round-trip time, `0` until the first keepalive pong.

## Plugins and services

| Member | Description |
| --- | --- |
| `getPlugin(name)` | The class-based plugin with that descriptor name, case-sensitive, or `nullptr`. Lua plugins and C API plugins are not `cs::Plugin` objects; reach them through `getPluginManager()->find(name)`. |

Cross-plugin services are registered and looked up through the registries, see [Native API: registries](@native-registries).

## Misc surface

| Member | Description |
| --- | --- |
| `broadcast(msg)` | Chat line to every connected player. |
| `broadcastTip(msg)` | Tip line to every connected player. |
| `broadcastPopup(msg)` | Popup line to every connected player. |
| `dispatchCommand(line)` | Runs `"/line"` as the console; `false` when the command failed. |
| `getIp()` / `getPort()` | The bind address and UDP port the listener accepts on. |
| `getMotd()` | The configured message of the day. |
| `getMaxPlayers()` | The configured player limit. |
| `getTps()` | Rolling TPS, `0..20`. |
| `getMspt()` | Mean tick cost in milliseconds. |
| `getCurrentTick()` | Uptime in server ticks, 20 per second. |
| `getDifficulty()` | The world difficulty, `0` peaceful to `3` hard. |
| `setDifficulty(d)` | Sets the difficulty, clamped to `0..3`, and re-syncs every connected client. |
| `getDefaultGamemode()` | The game mode new players spawn into, `0` survival to `3` spectator. |
| `shutdown()` | Stops the server: players are disconnected and the worlds are saved. |

## Beyond the facade

The facade is thin on purpose: the returned objects are the real core classes, and their public members are exported with `CS_API` visibility. A plugin that includes a core header — `cursestone/core/world/World.h` for example — calls those members directly, which is the supported way to reach deeper surface. The SDK ships that mirror in `include/cursestone/core/`.
