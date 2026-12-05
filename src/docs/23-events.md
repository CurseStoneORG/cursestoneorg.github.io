title: Events
section: Plugins
path: plugin/events
---
Events let a plugin react to what happens on the server. Lua plugins subscribe with `events.on` and can raise their own events with `events.fire`.

## Priorities

Listeners of the same event are called in priority order:

| Order | Priority |
| --- | --- |
| 1 | `LOWEST` |
| 2 | `LOW` |
| 3 | `NORMAL` |
| 4 | `HIGH` |
| 5 | `HIGHEST` |
| 6 | `MONITOR` |

Lower priorities run first, so higher ones have the last word on the outcome. `MONITOR` listeners run last and only observe the final result: they should not change the event.

## Cancellable events

A cancellable event can be cancelled by a listener, which stops the action. When a plugin cancels a block edit, the server tells the client the real state of the block so it does not desync.

## Event list

The events of this release, by category:

| Category | Events |
| --- | --- |
| Player | `PlayerPreLogin`, `PlayerCreation`, `PlayerJoin`, `PlayerQuit`, `PlayerChat`, `PlayerMove`, `PlayerTeleport`, `PlayerRespawn`, `PlayerDeath`, `PlayerGamemodeChange`, `PlayerInteract`, `PlayerInteractEntity`, `PlayerItemHeld`, `PlayerItemConsume`, `PlayerDropItem`, `PlayerAnimation`, `PlayerToggleSneak`, `PlayerToggleSprint`, `PlayerHungerChange`, `PlayerExhaust`, `PlayerBedEnter`, `PlayerBedLeave`, `PlayerBucketFill` |
| Block | `BlockPlace`, `BlockBreak`, `BlockUpdate`, `BlockBurn`, `BlockForm`, `BlockGrow`, `BlockSpread`, `LeavesDecay`, `DoorToggle`, `SignChange` |
| Entity | `EntitySpawn`, `EntityDespawn`, `EntityDeath`, `EntityDamage`, `EntityDamageByEntity`, `EntityRegainHealth`, `EntityEffect`, `EntityExplosion`, `EntityTeleport`, `EntityPortalEnter`, `ProjectileLaunch`, `ProjectileHit` |
| Inventory | `InventoryOpen`, `InventoryClose`, `InventoryClick`, `InventoryTransaction`, `InventoryPickupItem`, `CraftItem`, `FurnaceBurn`, `FurnaceSmelt` |
| World | `WorldLoad`, `WorldUnload`, `ChunkLoad`, `ChunkUnload`, `ChunkPopulate`, `WeatherChange` |
| Plugin | `PluginEnable`, `PluginDisable` |
| Network | `PacketReceive`, `PacketSend` |

The packet events need `settings.plugin-packet-hooks` to be enabled, see [Overview](@plugins).
