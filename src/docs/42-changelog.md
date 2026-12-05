title: Changelog
section: Project
path: project/changelog
---
A summary of the beta releases. The complete notes, in English and Spanish, are in the [changelogs folder](https://github.com/CurseStoneORG/CurseStone/tree/HEAD/changelogs) of the repository.

## v1.0.3

- Ported the vanilla MCPE 1.0.0 overworld generator, with rivers, mesa surfaces and vanilla plant rules.
- Vanilla double chests with 54 slots and synchronized viewers.
- Linux ARM64 builds and release archives.
- A configurable server list name in `cursestone.yml`.
- A client-lost report for sessions that die without a clean disconnect.
- `cursestone-bot`, a test client for login, chunk streaming, containers and furnaces.
- Mining is vanilla: drops depend on the tool and break speed is verified on the server.
- The first-party C layer moved to native C++, and chunk streaming, light updates and chat broadcasting got cheaper.
- Incomplete `server.properties` files are completed with the missing options.
- Fixed a RakLib session use-after-free, furnace interaction, chest lid animations, time synchronization and creative combat issues.

## v1.0.2

- Windows x86-64 support and platform-specific release archives.
- Nether portals, portal linking and travel between the Overworld and the Nether.
- Multiworld management with independent world ticking, loading, unloading and autosaving.
- Beds with sleeping and spawn points.
- Hunger and food mechanics, drinkable and splash potions, and 23 status effects.

## v1.0.1

- The Lua 5.4 plugin system with manifests, runtime bindings, built-in YAML and JSON parsers and the `/plugins` command.
- Plugin permission nodes and dynamic `/help`.
- New biomes, cave generation, lakes, tree types, villages and desert temples.
- Hunger, health synchronization and respawn handling.
- Persistent chest contents and block entities, improved crash diagnostics and `build_local.sh`.
