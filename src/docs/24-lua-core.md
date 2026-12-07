title: Lua API: core
section: Plugins
path: lua/core
---
The core globals every Lua plugin uses: logging, the plugin's own metadata and resources, and the private data folder. See [Lua plugins](@plugin-lua) for the manifest and the entry script, and [Overview](@plugins) for the sandbox and the trusted flag.

## log

```lua
log.info("HelloPlugin enabled")
log.warn("file not found, using defaults")
log.error("could not save the world")
```

| Function | Description |
| --- | --- |
| `log.info(msg)` | Informational line. |
| `log.warn(msg)` | Warning line. |
| `log.error(msg)` | Error line. |

Every line is prefixed with `[<plugin name>] ` and lands on the console and in the server log like a core line.

## plugin

| Member | Description |
| --- | --- |
| `plugin.name` | This plugin's name from the manifest. |
| `plugin.version` | This plugin's version. |
| `plugin.author` | This plugin's author. |
| `plugin.api` | The server plugin API version, for example `"2.0.0"`. |
| `plugin.include(path)` | Loads another Lua file of this plugin. The path is relative to the plugin folder and exact (`"src/lib/util.lua"`); the result is cached, so repeated calls run the file once. |
| `plugin.getResource(name)` | Reads `resources/<name>` inside the plugin folder and returns its content, or `nil` plus a reason. `resources/` is the only valid resource folder. |
| `plugin.saveResource(name, replace)` | Copies `resources/<name>` into the plugin's data folder, creating parent folders. `replace` overwrites an existing file. Returns `true`, or `false` plus a reason. |
| `plugin.listResources()` | The paths inside `resources/`, relative and recursive. |

`plugin.saveResource` installs a default config on first start:

```lua
plugin.saveResource("config.yml", false)
local config = data.loadYml("config.yml")
```

The global function `import("core/Example")` is the short form of `plugin.include`: it looks for the module inside the plugin's `src/`, the `.lua` extension is optional, and the result is cached like `require`.

## data

Every plugin owns the folder `data_pl/<plugin>/`, created when the plugin loads. All paths are relative to it and sanitized: absolute paths, `..` and backslashes are refused with an error, so a plugin cannot read or write outside its own folder.

| Function | Description |
| --- | --- |
| `data.read(file)` | Raw file content, or `nil` plus a reason. Lua strings are binary-safe, so this reads any file type. |
| `data.write(file, text)` | Creates or overwrites the file. Returns `true`, or `nil` plus a reason. |
| `data.exists(file)` | Whether the file exists. |
| `data.delete(file)` | Deletes the file; `false` when it did not exist. |
| `data.list()` | The entry names of the data folder. |
| `data.loadYml(file)` | Parses the file as YAML into a table, or `nil` plus a reason. |
| `data.saveYml(file, table)` | Writes the table as YAML, overwriting the file. |
| `data.loadJson(file)` | Parses the file as JSON into a table, or `nil` plus a reason. |
| `data.saveJson(file, table)` | Writes the table as JSON, overwriting the file. |

```lua
data.saveYml("homes.yml", { [playerName] = { x = 12, y = 64, z = -8 } })
local homes = data.loadYml("homes.yml")
```

Subfolders inside the data folder work: the parent folders are created on write, and `data.list` returns only the top-level entries of the folder.
