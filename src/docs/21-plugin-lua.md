title: Lua plugins
section: Plugins
path: lua/index
---
A Lua plugin is a folder inside `plugins/` with a `plugin.yml` manifest and a Lua entry script.

## Layout

```
plugins/
  HelloPlugin/
    plugin.yml
    src/
      main.lua
```

The entry script must live in `src/`. When the manifest has no `main` key, the server loads `src/main.lua`. A folder with a `main.lua` but no `plugin.yml` is not loaded: the manifest is the only accepted entry point.

## plugin.yml

```
name: HelloPlugin
version: 1.0.0
author: You
```

| Key | Description |
| --- | --- |
| `name` | Plugin name. Defaults to the folder name. |
| `main` | Entry script, a relative path inside `src/`. Defaults to `src/main.lua`. |
| `version` | Plugin version. |
| `author` | Plugin author. |
| `api` | API version the plugin targets. Defaults to the server API version. |
| `depend` | Plugins that must be present. A single name or a list. |
| `softdepend` | Plugins that are optional. They only affect load order when present. |
| `loadBefore` | Plugins that should load after this one. |
| `trusted` | `true` runs the plugin without the sandbox. Defaults to `false`. |

## Entry script

The entry script returns a table. The server calls `onEnable` when the plugin is enabled and `onDisable` when it is disabled.

```lua
local M = {}

function M.onEnable()
    log.info("HelloPlugin enabled")
end

function M.onDisable()
    log.info("HelloPlugin disabled")
end

return M
```

Global functions named `onEnable` and `onDisable` are used when the returned table does not define them.

## The API

The API is exposed as global tables. A call on a global uses a dot, for example `log.info("message")`; a call on a handle uses a colon, for example `world:setBlock(x, y, z, id)`. The surface is documented per area:

| Page | Globals |
| --- | --- |
| [Core: log, plugin and data](@lua-core) | `log`, `plugin`, `import`, `data` |
| [Server and players](@lua-players) | `server`, `player`, `effects`, the player handle |
| [Worlds and entities](@lua-worlds) | world handles, `sounds` |
| [Scheduler and commands](@lua-scheduler-commands) | `scheduler`, `commands` |
| [Registries](@lua-registries) | `registries` |
| [Events](@events) | `events` |

Every function carries a capability, either sandbox or trusted. Trusted functions are available only to plugins with `trusted: true`, and a capability a plugin lacks hides the method. The API descriptor in `src/plugin/api/Descriptor.h` is the single source of truth for the surface, and it also generates the native SDK, so both stay in sync.

## Sandbox

A plugin runs sandboxed by default: the `io`, `os`, `package` and `debug` libraries are closed, and the instruction, time and error limits of [Overview](@plugins) apply. A trusted plugin has none of these restrictions. Mark a plugin as trusted only when you control its code.
