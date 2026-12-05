title: Worlds
section: Server
path: server/worlds
---
CurseStone loads, saves and ticks worlds on its own. This page covers how worlds are generated and stored, and how several of them run at once.

## Storage format

The format is set by `world.format` in `cursestone.yml`:

- `anvil` is the default.
- `leveldb` stores the world in a LevelDB database.

## Generators

`world.generator` selects the generator for the default world: `normal`, `flat`, `nether` or `void`. The setup wizard asks for it as the world type.

The `normal` generator is a port of the vanilla MCPE 1.0.0 overworld generator. It produces biomes with a sturdy layout, natural relief, rivers that carve their own beds and valleys, mesa surfaces with hardened clay bands, caves, lakes, several tree types, villages and desert temples. Terrain is sampled in world block coordinates so it matches across chunk borders.

Liquids follow the vanilla 1.0.0 flow engine: generated water and lava are saved settled, and saved still liquids wake up when their chunk loads.

`world.spawn-pregen-radius` controls how much of the spawn area is generated at boot.

## The Nether

The Nether has its own generator, portals, portal linking and coordinate conversion, so players can travel between the Overworld and the Nether.

## Several worlds

Worlds are loaded and unloaded at runtime and tick independently. Plugins manage them through `server.loadWorld`, `server.unloadWorld` and `server.worlds` of the Lua API.

## Saving

Worlds are saved every `settings.autosave-ticks` ticks and whenever you run `/save`. Chunk generation, encoding, compression and saves share the async worker pool, see `settings.async-workers` in [Configuration](@configuration).

## Known limitations

These apply to v1.0.3:

- Furnace generation is disabled in the vanilla generator while a crash on touching a naturally generated furnace is investigated.
- Generated structures do not contain chests yet.
- CurseStone does not implement every vanilla mechanic.
