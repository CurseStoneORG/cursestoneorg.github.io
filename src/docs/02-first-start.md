title: First start
section: Server
path: server/first-start
---
The first time the server starts it has no configuration, so it runs a short setup wizard in the console.

## The setup wizard

| Question | Default | Written to |
| --- | --- | --- |
| Server name | `CurseStone` | `motd` in `server.properties` |
| Maximum players | `20` | `max-players` |
| Port | `19132` | `server-port` |
| World name | `world` | `world-name` |
| World type | `normal` | `world.generator` in `cursestone.yml` |
| Default game mode | `0` | `gamemode` |
| Difficulty | `1` | `difficulty` |
| Whitelist | no | `white-list` |

The wizard writes two files: `server.properties` for the basic settings and `cursestone.yml` for the advanced ones. See [Configuration](@configuration) for every option.

## Incomplete configuration files

A `server.properties` that exists but is empty, or holds only a couple of options, is completed with every missing option on start. Hosting panels such as Pterodactyl often ship such a short file.

## Connect

In Minecraft: Pocket Edition, add a server with the address of the machine and port `19132`. The server listens on that port over UDP.

The server name shown in the client list comes from `motd` in `server.properties`. When `settings.motd` is set in `cursestone.yml`, that value wins.

## Stop the server

Type `stop` in the console. Use `save` to write the worlds to disk at any time. Worlds are also saved automatically, see `settings.autosave-ticks` in [Configuration](@configuration).
