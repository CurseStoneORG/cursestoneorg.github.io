title: Overview
section: Plugins
path: plugin/index
---
CurseStone loads two kinds of plugins from the `plugins/` folder:

| Kind | Form | Language |
| --- | --- | --- |
| [Lua plugin](@plugin-lua) | A folder with a `plugin.yml` manifest | Lua 5.4, bundled with the server |
| [Native plugin](@plugin-native) | A bare `.so` or `.dll` file, with no manifest | C++20, built with the portable SDK |

A folder is always a Lua plugin. A `plugin.yml` that points to a library is refused with a hint to move the library out of the folder into `plugins/` and delete the manifest.

## Load order

Lua plugins declare `depend`, `softdepend` and `loadBefore` in their manifest. The server orders them so that dependencies load first. A plugin whose required dependency is missing fails to load with a diagnostic that suggests installing it or moving it to `softdepend`.

## Managing plugins

- `/plugins` lists the loaded plugins.
- `/plugins reload` reloads them.

## Limits

Lua plugins run in a sandbox with three limits, set in `cursestone.yml`:

| Option | Default | Meaning |
| --- | --- | --- |
| `settings.plugin-instruction-limit` | `1000000` | Lua instructions per call. |
| `settings.plugin-time-limit-ms` | `100` | Milliseconds per call. |
| `settings.plugin-max-errors` | `10` | Consecutive errors before the plugin is disabled. |

Native plugins run inside the server process and are not sandboxed. Install only native plugins you trust.

## Packet hooks

Native plugins can read and react to network packets through the optional receive and send hooks. They are off by default: enable `settings.plugin-packet-hooks` in `cursestone.yml`, and each plugin must also opt in at runtime.
