title: Configuration
section: Server
path: server/configuration
---
CurseStone reads two files from its data folder: `server.properties` for the basic settings and `cursestone.yml` for the advanced ones. Both are created on the first start, and a missing option is filled in with its default. Resource packs live in their own folder with a `packs.yml`; see [Resource packs](@resource-packs).

## server.properties

| Option | Default | Description |
| --- | --- | --- |
| `motd` | `CurseStone Server` | Server name shown in the client list. `settings.motd` in `cursestone.yml` overrides it when set. |
| `server-ip` | `0.0.0.0` | Address to listen on. |
| `server-port` | `19132` | Port to listen on. |
| `max-players` | `20` | Maximum number of players. |
| `gamemode` | `0` | Default game mode. |
| `difficulty` | `1` | Difficulty. |
| `white-list` | `false` | Only listed players can join. |
| `online-mode` | `false` | Authentication mode. |
| `view-distance` | `8` | Render distance in chunks. |
| `rcon.enabled` | `false` | Remote console on or off. |
| `rcon.port` | `25575` | Port the remote console listens on. |
| `rcon.password` | empty | Password remote console clients authenticate with. |
| `max-mobs` | `1000000` | Ceiling of the mob record map. Records exist only for chunks that players have loaded, so this bounds worst-case memory at about 200 bytes per record, not tick cost. |
| `world-name` | `world` | Name of the default world. |
| `world-seed` | empty | World seed. Empty or `0` selects a random seed. |

## Remote console

With `rcon.enabled=true` and a non-empty `rcon.password`, the server accepts remote console clients on `rcon.port`. The console speaks the Source RCON protocol over TCP, so any standard RCON client works: the client authenticates with `rcon.password` and then sends commands that run exactly as if they were typed into the server console, with the command output returned as the response. Without the password, or with `rcon.enabled=false`, the console stays off. A port that cannot bind only disables the console; the server starts anyway.

## cursestone.yml

### settings

| Option | Default | Description |
| --- | --- | --- |
| `motd` | placeholder | Server name shown in the client list. Replace the placeholder with your own name. |
| `async-workers` | `8` | Threads of the async task pool, shared by chunk generation, encoding, compression and saves. `0` uses one thread per CPU core, which suits phones and small panels. |
| `autosave-ticks` | `6000` | Ticks between automatic saves. 6000 ticks are five minutes at 20 TPS. |
| `debug-mode` | `false` | Shows all debug output in the console: packet traces, RakNet diagnostics, hexdumps and verbose gameplay traces. |
| `client-debug` | `false` | Logs every packet each client sends or receives as a `[CLIENT-DEBUG]` line with the packet name and size. The lines appear in the debug output, so `debug-mode` must be on to see them. |
| `plugin-packet-hooks` | `false` | Lets plugins arm the optional packet receive and send hooks. Each plugin must also opt in at runtime. Keep it off unless you trust every plugin. |
| `console-color` | `auto` | `auto` colors the console when stdout is a terminal, `always` forces ANSI colors, `never` writes plain text. |
| `plugin-instruction-limit` | `1000000` | Lua instructions per call. `0` is unlimited. |
| `plugin-time-limit-ms` | `100` | Milliseconds per call. `0` is unlimited. |
| `plugin-max-errors` | `10` | Consecutive errors before a plugin is disabled. `0` never disables it. |

### gameplay

| Option | Default | Description |
| --- | --- | --- |
| `keep-inventory` | `false` | Players keep their items when they die. |
| `bed-spawn` | `true` | Sleeping in a bed, or tapping it, sets the respawn point. Breaking that bed restores the world spawn. |

### world

| Option | Default | Description |
| --- | --- | --- |
| `format` | `anvil` | World storage format: `anvil` or `leveldb`. |
| `generator` | `normal` | World generator: `normal`, `flat`, `nether` or `void`. |
| `spawn-pregen-radius` | `-1` | Pre-generation of the spawn area at boot. `-1` follows `view-distance`, `0` disables it, and `1` to `16` is a fixed radius in chunks. |

### memory

| Option | Default | Description |
| --- | --- | --- |
| `max-mb` | `512` | Memory budget of the garbage collector, in MB. |
| `gc-interval-ticks` | `200` | Ticks between collections. 200 ticks are ten seconds at 20 TPS. |

### traffic

These options limit abusive network sources.

| Option | Default | Description |
| --- | --- | --- |
| `pacing` | `true` | Drops datagrams from sources over their budgets and paces repeat offenders. |
| `max-packets-per-tick` | `250` | Datagrams per source per tick. `0` turns the limit off. |
| `max-pings-per-sec` | `30` | List pings per source per second. |
| `max-handshakes-per-sec` | `25` | Handshake requests per source per second. |
| `max-new-sessions-per-sec` | `6` | New sessions per source per second. |
| `max-sessions-per-ip` | `4` | Concurrent sessions from one source address. |
| `strikes-before-pacing` | `1` | Budget overflows before pacing starts. |
| `pacing-hold-ms` | `3000` | First hold. It doubles for every repeat offense. |
| `pacing-hold-max-ms` | `60000` | Ceiling of the escalation. |
| `pacing-expire-ms` | `30000` | Lifetime of an idle tracking entry. |
