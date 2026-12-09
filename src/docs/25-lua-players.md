title: Lua API: server and players
section: Plugins
path: lua/players
---
The `server` and `player` globals. Everything here is keyed by player name: a call re-resolves the live player on every invocation, so a name that went offline answers `false` or `nil` and no stale handle is ever kept. Trusted-only functions need `trusted: true` in the manifest, see [Overview](@plugins).

## server

| Function | Description |
| --- | --- |
| `server.broadcast(msg)` | Chat line to every connected player. Trusted. |
| `server.broadcastTip(msg)` | Tip line to every connected player. Trusted. |
| `server.broadcastPopup(msg)` | Popup line to every connected player. Trusted. |
| `server.dispatchCommand(line)` | Runs the line as the console through the real command map; `false` on an empty line or a failed command. Trusted. |
| `server.shutdown()` | Stops the server the way `/stop` does: the current tick finishes, players are disconnected and the worlds are saved. Trusted. |
| `server.getDifficulty()` | The difficulty, `0` peaceful to `3` hard. |
| `server.setDifficulty(d)` | Sets the difficulty, clamped to `0..3`, and tells every connected client. Trusted. |
| `server.getDefaultGamemode()` | The game mode new players spawn into. |
| `server.ip()` / `server.port()` | The address and port the listener accepts on. |
| `server.motd()` / `server.maxPlayers()` | The configured server list name and player limit. |
| `server.tps()` / `server.mspt()` / `server.currentTick()` | Rolling TPS, mean tick cost in milliseconds and uptime in ticks. |
| `server.plugins()` | One `{name, author, version, kind, enabled}` row per loaded plugin, Lua and native alike. |
| `server.players()` | The names of every online player. |
| `server.getPlayer(name)` | The player handle, or `nil` when nobody is online under that name. |
| `server.worlds()` | The names of the loaded worlds. |
| `server.getWorld(name)` | The world handle, or `nil` when no world carries that name. |
| `server.defaultWorld()` | The default (spawn) world handle. |
| `server.loadWorld(name, gen, seed)` | Loads or creates a world and returns its handle. `gen` is `"normal"`, `"flat"`, `"nether"`, `"void"` or `"empty"` (`"normal"` by default); `seed` `0` derives one from the clock. Created worlds persist in `worlds/worlds.manifest` and load again after a restart. |
| `server.unloadWorld(name)` | Unloads the world; `false` for the default world or when the unload is cancelled. |
| `server.isWorldLoaded(name)` | Whether the world is loaded. |

```lua
local world = server.loadWorld("creative", "flat")
server.broadcast("Creative world is open")
```

The world handle is documented on [Worlds and entities](@lua-worlds).

## player

Every function takes the player name as its first argument and returns `false` (or `nil`) when nobody is online under it.

| Function | Description |
| --- | --- |
| `player.message(name, msg)` | Chat line to the player. |
| `player.tip(name, msg)` | Floating tip above the hotbar. |
| `player.popup(name, msg)` | Popup above the hotbar. |
| `player.kick(name, reason)` | Disconnects the player; `reason` defaults to a generic line. Trusted. |
| `player.teleport(name, x, y, z)` | Teleports inside the current world. Trusted. |
| `player.teleportWorld(name, world, x, y, z)` | Teleports to another world by name. |
| `player.getWorld(name)` | The player's world handle, or `nil`. |
| `player.isOp(name)` | Whether the player is an operator. |
| `player.getHealth(name)` | Current health. |
| `player.setHealth(name, hp)` | Sets health. Trusted. |
| `player.setPermission(name, node, value)` | Grants or revokes a permission node in memory. Trusted. |
| `player.hasPermission(name, node)` | Whether the player holds the node. |
| `player.giveItem(name, id, count, meta, customName)` | Adds a stack to the inventory; `count` defaults to 1, `meta` to 0, and `customName` is the visible item name with `§` color codes. Trusted. |
| `player.getHeldItem(name)` | `id`, `meta`, `count` and `customName` of the held hotbar stack; `customName` is `nil` for an unnamed item, everything is `nil` when the player is offline. |
| `player.setNameTag(name, tag)` | The nametag above the head and in the server list. Trusted. |
| `player.getNameTag(name)` | The current nametag. |
| `player.setDisplayName(name, name2)` | The chat-only name. Trusted. |
| `player.getDisplayName(name)` | The current display name. |
| `player.getPosition(name)` | `x`, `y`, `z` of the feet position. |
| `player.getRotation(name)` | `yaw`, `pitch` of the view. |
| `player.setRotation(name, yaw, pitch)` | Turns the camera; the client view is re-synced. Trusted. |
| `player.setMotion(name, x, y, z)` | Pushes the player, for knockback and launches. Trusted. |
| `player.playSound(name, sound, x, y, z, pitch)` | Plays one catalog sound at the position for this player; `pitch` `0` keeps the client default. |
| `player.kill(name)` | Kills through the normal death pipeline (death screen, drops, event). Trusted. |
| `player.getSkin(name)` | `id` and raw RGBA `data` of the current skin; `nil` when nobody is online under the name. |
| `player.getAddress(name)` | The address the player logged in from. Trusted. |
| `player.getPort(name)` | The client port of the login. Trusted. |
| `player.getPing(name)` | Round-trip time in milliseconds; `0` until the first keepalive pong. Trusted. |
| `player.getUniqueId(name)` | The UUID the login handed out. Trusted. |
| `player.getGamemode(name)` | The current game mode. |
| `player.setGamemode(name, gm)` | The switch behind `/gamemode`: fires the cancellable `PlayerGamemodeChange` event. Trusted. |
| `player.addEffect(name, id, ticks, amplifier)` | Applies an effect; `amplifier` defaults to `0`. `false` for an unknown target or id, a non-positive duration, or when the running effect is at least as strong. Trusted. |
| `player.removeEffect(name, id)` | Removes the effect; `true` when the player had it. Trusted. |
| `player.hasEffect(name, id)` | Whether the effect is running. |
| `player.getEffect(name, id)` | `{id, name, duration, amplifier}` of the running effect, or `nil`. |
| `player.getEffects(name)` | The list of those tables; `nil` when nobody is online under the name. |
| `player.clearEffects(name)` | Removes every effect. Trusted. |

```lua
commands.register("feed", { description = "Refill your hunger" }, function(sender)
    player.setHealth(sender.name, 20)
    commands.reply(sender, "Fed")
end)
```

## Effects

Effect ids are the vanilla ids and every id registered through `registries.registerEffect`, see [Registries](@lua-registries). The `effects` global is the catalog the player and world surfaces take their ids from:

| Function | Description |
| --- | --- |
| `effects.list()` | Every known effect as `{id, name, color, bad, instant, custom}` rows, vanilla first. |
| `effects.get(id)` | One row, or `nil` for an unknown id. |

`color` is the particle tint as a number, `bad` marks harmful effects, `instant` the ones that fire once, and `custom` is `true` for ids a plugin registered.

## The player handle

`server.getPlayer(name)` returns a handle that carries the name. Every property and method re-resolves the live player, so a handle stays safe to store: once the player quits, reads answer empty values and actions return `false`.

| Member | Description |
| --- | --- |
| `p.name` | The player name. |
| `p.isOnline` | Whether the player is still online. |
| `p.isOp` | Whether the player is an operator. |
| `p.position` | `x`, `y`, `z` of the feet. |
| `p.health` | Current health. |
| `p.world` | The player's world handle. Trusted. |
| `p.address`, `p.port`, `p.ping`, `p.uniqueId` | Login address and port, round-trip time in milliseconds (`0` until the first keepalive pong) and the login UUID. Trusted. |
| `p:sendMessage(msg)` | Chat line to the player. |
| `p:setHealth(hp)` | Sets health. Trusted. |
| `p:teleport(x, y, z)` | Teleports. Trusted. |
| `p:playSound(sound, x, y, z, pitch)` | Plays a sound for this player. |
| `p:kill()` | Kills through the normal death pipeline. Trusted. |

Every `player.*` action also works as a method on the handle: `p:message("hi")`, `p:kick("bye")`, `p:getHeldItem()`.
