title: Diagnostics
section: Server
path: server/diagnostics
---
CurseStone has several tools to find out why a server is slow, disconnects players or crashes.

## Status

`/status` prints server RAM, TPS, players, plugins, the save pipeline and the tick time of each world, including the per-tick cost of the light engine. Every world line carries its chunk count, its tile-entity count and an entity meter: the live entities broken down into mobs (metered against the world mob cap and colored by fill), items, projectiles, experience orbs, physics bodies, floating text and plugin entities.

## Workbench

`/workbench` runs a diagnostics session with six modules:

- A TPS monitor that records the real TPS every second.
- A tick profiler that times each phase of a server tick.
- A packet logger for every incoming and outgoing packet.
- RakLib statistics: counters for sent, received and retransmitted datagrams.
- A network watchdog on its own thread, which detects stalls of the main thread.
- A disconnect dump that captures the server state when a player disconnects.

| Command | Description |
| --- | --- |
| `/workbench start` | Start collecting. |
| `/workbench status` | Print the current state to the console. |
| `/workbench report` | Export a snapshot to `./workbench/<timestamp>_snapshot/`. |
| `/workbench stop` | Stop collecting and export the reports to `./workbench/<timestamp>/`. |

Attach a report when you open an issue about performance or disconnects.

## Crash dumps

When the server hits a fatal error it writes a JSON crash dump with the reason and a backtrace. Release builds ship with debug symbols, so the backtrace points to source lines. Attach the dump to your bug report.

## Client-lost reports

When a session dies without a clean disconnect, the server writes a client-lost report that helps with network diagnostics.

## Console output

Debug output is hidden by default. Set `settings.debug-mode: true` in `cursestone.yml` to show packet traces, RakNet diagnostics, hexdumps and verbose gameplay traces. See [Configuration](@configuration).
