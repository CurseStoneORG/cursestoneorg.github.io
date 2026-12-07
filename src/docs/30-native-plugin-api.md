title: Native API: plugin
section: Plugins
path: native/plugin-api
---
A native plugin subclasses `cs::Plugin` from `cursestone/Plugin.h`, overrides the hooks it needs and stamps its metadata with the `CS_PLUGIN` macro. See [Native plugins](@plugin-native) for the build; this page is the class contract.

## Lifecycle

| Hook | Runs when | Return value |
| --- | --- | --- |
| `bool onLoad()` | Once after the library loads, before any enable. The descriptor is read and the server pointer is valid. | `false` discards the plugin. |
| `bool onEnable()` | After every `onLoad` ran, dependencies first. | `false` disables and discards the plugin. |
| `void onDisable()` | Before the library unloads: on `/plugins reload` and on shutdown. Undo here what `onEnable` did. | Nothing. |

Everything runs on the main server thread. Hooks run in dependency order: a plugin with `depend` entries sees every dependency enabled before its own `onLoad`. A hook that throws is caught and logged; the server never unwinds.

Registrations are cleaned up for the plugin where the core tracks them: listeners, tasks, commands, registry entries and packet-hook arming die with the plugin on disable. Anything the plugin allocated itself is its own to release.

## Registration macros

```cpp
CS_PLUGIN(MyPlugin, "MyPlugin", "1.0.0", "You")
```

```cpp
CS_PLUGIN_DEPENDS(Economy, "Economy", "2.1.0", "You",
                  ("Teleport", "Bank"),   // hard dependencies
                  ("ChatChannels"),       // soft dependencies
                  ("Motd"))               // loads after Economy
```

`CS_PLUGIN_DEPENDS` carries the three dependency lists as parenthesized groups, so one argument can hold several names. Hard dependencies must exist and load first; soft dependencies and `loadBefore` only order loading when the named plugin is present. Names are matched case-insensitively, and cycles are refused. Both macros export the two entry symbols the server looks up after loading the library.

## Accessors

| Member | Description |
| --- | --- |
| `getServer()` | The live `cs::Server` facade, valid for the whole plugin lifetime. |
| `getLogger()` | The plugin's own logger. |
| `getConfig()` | The plugin's `config.yml`. |
| `getDataFolder()` | The plugin's private folder, `data_pl/<plugin>`. |
| `getName()` | The descriptor name; the file stem when it was left empty. |
| `getVersion()` | The descriptor version, empty when unset. |
| `getAuthor()` | The descriptor author, empty when unset. |
| `isEnabled()` | True between a successful `onEnable` and `onDisable`. |

## Logger

```cpp
getLogger().info("loaded %d worlds", count);
getLogger().warn("config key %s is missing", key);
getLogger().debug("tick cost %.2f ms", ms);
```

`info`, `warn`, `error` and `debug` are printf-style; every line carries the `[<plugin name>]` prefix and goes to the console and the log. `debug` is visible only with `settings.debug-mode` enabled, see [Diagnostics](@diagnostics).

## Config

The config is a flat `key: value` file created on demand inside the data folder. Keys are plain strings: no nesting and no lists; a plugin that needs structure writes its own files inside `getDataFolder()`. Values are stored verbatim and the typed getters parse per call, so a hand-written `"true"`, `"1"` or `"on"` reads back through any getter.

| Member | Description |
| --- | --- |
| `get(key, def)` | String value, or the default when absent. |
| `getInt(key, def)` | Integer value, or the default when absent or unparsable. |
| `getBool(key, def)` | Boolean value, or the default. |
| `getDouble(key, def)` | Floating-point value, or the default. |
| `set(key, value)` / `setInt` / `setBool` / `setDouble` | Write a value; nothing persists until `save()`. |
| `has(key)` | Whether the key has a value. |
| `remove(key)` | Drops the key; nothing persists until `save()`. |
| `save()` | Writes the values to `config.yml`, keys sorted. |
| `reload()` | Re-reads the file and discards unsaved changes. |

## Load checks

The server looks up the entry symbols right after loading the library and refuses a file that has none of them with the `E1008` diagnostic. The `api` claim in the descriptor is checked with semantic-versioning rules against the server: the major must match and the minor must not be newer, otherwise the load is refused with `E1002`. A descriptor without a claim counts as built against the running server. See [Native plugins](@plugin-native) for the platform rules.
