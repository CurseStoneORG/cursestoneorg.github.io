title: Commands
section: Server
path: server/commands
---
Commands run from the console or from a player in game. Most of them need a permission node named `cursestone.command.<name>`, which operators have by default. `/help`, `/list` and `/version` need none.

## Built-in commands

| Command | Description |
| --- | --- |
| `/help` | Show the commands available to you. |
| `/version` | Show server version information. |
| `/list` | List online players. |
| `/status` | Show server RAM, TPS, players, plugins and world tick time. |
| `/plugins [reload]` | List loaded plugins. For operators only. |
| `/workbench` | Server diagnostics: `start`, `stop`, `status` and `report`. See [Diagnostics](@diagnostics). |
| `/save` | Save the worlds. |
| `/stop` | Stop the server. |
| `/say <message>` | Broadcast a message. |
| `/op <player>` | Grant operator rights. |
| `/deop <player>` | Revoke operator rights. |
| `/kick <player> [reason]` | Kick a player. |
| `/kill <player>` | Kill a player. |
| `/gamemode <0\|1\|2> [player]` | Set the game mode. |
| `/teleport <x> <y> <z>` | Teleport the player. |
| `/give` | Give items to a player. |
| `/effect` | Add or remove potion effects. The effect is an id or a name. |
| `/time <set\|add\|get> [value]` | Set, advance or read the time. |
| `/seed` | Show the world seed: for a player, the seed of the world they are in; from the console, the default world's. |
| `/weather` | Set the weather. |
| `/title <player> <title\|subtitle\|actionbar\|clear\|reset\|times> ...` | Display an on-screen title, subtitle or action bar text for a player, and clear, reset or time them. |

Run a command without arguments to see its exact usage.

## Aliases

| Alias | Command |
| --- | --- |
| `/?` | `/help` |
| `/ver`, `/about` | `/version` |
| `/pl` | `/plugins` |
| `/tp` | `/teleport` |
| `/gm` | `/gamemode` |

## Worlds

There is no built-in `/worlds` command. Loading, unloading and moving between worlds belong to plugins, which can tailor the flow with selection menus, permissions or warps. See [Worlds](@worlds).

## Plugin commands

Plugins add their own commands and aliases, and they appear in `/help`. See [Lua plugins](@plugin-lua).
