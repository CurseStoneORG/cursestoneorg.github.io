title: Lua API: worlds and entities
section: Plugins
path: lua/worlds
---
World handles come from `server.getWorld`, `server.defaultWorld`, `server.loadWorld` and `player.getWorld` (see [Server and players](@lua-players)). A handle carries the world name: every call resolves the world again, and once it is unloaded the methods return `nil` or `false`. Handle methods use the colon syntax, `world:setBlock(x, y, z, id)`.

## Identity and time

| Function | Description |
| --- | --- |
| `world:name()` | The world name. |
| `world:seed()` | The world seed. |
| `world:dimension()` | `0` for the surface, `1` for the Nether. |
| `world:generator()` | The generator token: `"normal"`, `"flat"`, `"nether"`, `"void"` or `"empty"`. |
| `world:isDefault()` | Whether this is the default (spawn) world; the default world never unloads. |
| `world:time()` | The world time, `0..24000`. |
| `world:getTime()` / `world:setTime(t)` | Reads or moves the clock; `setTime` pushes the new time to every viewer. |
| `world:getSpawn()` | `x`, `y`, `z` of the world spawn. |
| `world:setSpawn(x, y, z)` | Moves the spawn, the compass target of the players inside. Trusted. |
| `world:save()` | Flushes dirty chunks and the level data to disk. |
| `world:unload()` | Unloads the world; `false` for the default world or when cancelled. Trusted. |
| `world:playerCount()` | How many players stand in the world. |
| `world:getPlayers()` | The names of the players inside. |
| `world:isChunkLoaded(cx, cz)` | Whether the chunk is in the cache; arguments are chunk coordinates. |
| `world:chunkCount()` | How many chunks are resident. |

## Blocks

| Function | Description |
| --- | --- |
| `world:getBlock(x, y, z)` | The block id, `0` outside loaded chunks. |
| `world:blockId(x, y, z)` | The block id, same as `getBlock`. |
| `world:getBlockMeta(x, y, z)` | The block metadata, `0..15`. |
| `world:setBlock(x, y, z, id, data)` | Writes one block; the chunk is forced resident and every viewer of the block is refreshed. `data` is optional. |
| `world:fill(x1, y1, z1, x2, y2, z2, id, data)` | Bulk write between two corners in any order. Returns the cells written, or `-1` when the volume exceeds the cap of 32768. Trusted. |
| `world:setBlocks({{x, y, z, id, meta}, ...})` | Bulk write for an arbitrary cell list, five numbers per cell. Same contract as `fill`. Trusted. |
| `world:getBlocks(x1, y1, z1, x2, y2, z2)` | Bulk read: `{id, meta, ...}` pairs in the same order `fill` writes, so a plugin can snapshot and put the original back with `setBlocks`. `nil` over the cap. |

## Particles and sound

| Function | Description |
| --- | --- |
| `world:spawnParticle(x, y, z, type, data)` | Spawns one particle; `type` is a name (`"flame"`, `"heart"`, `"terrain"`, ...) or a raw id, `data` the particle payload. |
| `world:spawnBlockParticles(x, y, z, id, data)` | The block break burst with its dig sound. |
| `world:spawnSplashParticles(x, y, z, rgb)` | The splash potion shatter in `0xRRGGBB`. |
| `world:playSound(x, y, z, sound, pitch)` | Plays one catalog sound at the position for its viewers; `sound` is a catalog name (`"random.click"`, `"random.explode"`, ...) or a decimal id. Returns whether the sound was known. |
| `world:levelEvent(evid, x, y, z, data)` | The raw level event broadcast. Trusted. |
| `sounds.list()` | The playable-sound catalog: a list of `{id, name}` rows. Any `name` or `id` from it is what `world:playSound` and `player.playSound` accept. |

## Floating text

A floating text is an invisible carrier whose nametag is the text; `\n` splits it into the title line and the body lines below it.

| Function | Description |
| --- | --- |
| `world:spawnFloatingText(x, y, z, text, ttl)` | Spawns one and returns its entity id, or `nil` at the per-world cap. `ttl` is in ticks, `0` keeps it until removed. |
| `world:moveFloatingText(id, x, y, z)` | Repositions it. |
| `world:setFloatingText(id, text)` | Replaces the text. |
| `world:setFloatingTextTitle(id, text)` | Replaces only the title line. |
| `world:setFloatingTextBody(id, text)` | Replaces only the body lines. |
| `world:setFloatingTextVisible(id, visible)` | Hides or shows it. |
| `world:setFloatingTextFollow(id, eid)` | Anchors it over one entity, `0` pins it back to its spot. |
| `world:setFloatingTextFollowPlayer(id, name)` | Anchors it over one player resolved by name. |
| `world:setFloatingTextViewers(id, names)` | Viewer allow list, a table of player names; `nil` or `{}` renders it for everyone. |
| `world:getFloatingTexts()` | The list of `{id, x, y, z, text, title, body, visible, follow}` rows. |
| `world:removeFloatingText(id)` | Despawns it. |

## Entities

| Function | Description |
| --- | --- |
| `world:spawnEntity(type, x, y, z, yaw, pitch)` | Spawns one standing mob without AI or physics. `type` is a name (`"zombie"`, `"cow"`, ...) or a network id; returns the entity id, or `false`. |
| `world:spawnEntityTo(playerName, type, x, y, z)` | Spawns it visible only to that player. Trusted. |
| `world:entityTypes()` | The map of supported type names to network ids. |
| `world:moveEntity(id, x, y, z, yaw)` | Repositions a mob. |
| `world:removeEntity(id)` | Despawns a mob. |
| `world:getEntity(id)` | `{id, type, name, x, y, z, yaw, pitch}`, or `nil`. |
| `world:getEntities()` | The list of those tables. |
| `world:entityObject(eid)` | The entity object for deeper calls. Trusted. |
| `world:despawnEntityFrom(playerName, id)` | Removes a player-only entity. Trusted. |
| `world:getEntityHealth(id)` / `world:setEntityHealth(id, hp)` | Reads or writes mob health. Trusted on write. |
| `world:getEntityMaxHealth(id)` / `world:setEntityMaxHealth(id, hp)` | Reads or writes the health ceiling. Trusted on write. |
| `world:damageEntity(id, amount)` | Pushes the amount through the normal damage pipeline. Trusted. |
| `world:setEntityNameTag(id, tag)` / `world:getEntityNameTag(id)` | The nametag of a mob. Trusted. |
| `world:getEntitySkin(id)` / `world:setEntitySkin(id, skin)` | The skin data of a human-shaped entity. Trusted. |
| `world:addEntityEffect(eid, id, ticks, amplifier)` | Applies an effect to a mob; `amplifier` defaults to `0`. `false` for an unknown id, a non-positive duration, or when the running effect is at least as strong. Trusted. |
| `world:removeEntityEffect(eid, id)` | Removes the effect; `true` when the mob had it. Trusted. |
| `world:hasEntityEffect(eid, id)` / `world:getEntityEffect(eid, id)` | Whether the effect is running, and its `{id, name, duration, amplifier}` row. |
| `world:getEntityEffects(eid)` | The list of those rows. |
| `world:clearEntityEffects(eid)` | Removes every effect. Trusted. |
| `world:lookAt(id, x, y, z)` | Turns a mob toward the point. Trusted. |
| `world:setEntityNoAi(id, noAi)` / `world:getEntityNoAi(id)` | Freezes or unfreezes mob behavior. Trusted. |
| `world:createExplosion(x, y, z, power)` | A standard explosion with block damage and knockback. Trusted. |
| `world:spawnPrimedTnt(x, y, z, fuse, vx, vy, vz)` | Spawns one primed TNT block; `fuse` defaults to 80 ticks and the motion is optional. |
| `world:afterTicks(ticks, fn)` | Runs `fn` every `ticks` ticks, the first call after the same delay, and returns the task id. The task dies with the plugin; cancel it with `scheduler.cancel`. |

```lua
local eid = world:spawnEntity("zombie", 12, 64, -8)
world:setEntityNameTag(eid, "§cGuard")
world:setEntityNoAi(eid, true)
```
