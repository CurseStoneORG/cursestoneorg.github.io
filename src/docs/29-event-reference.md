title: Event reference
section: Plugins
path: plugin/event-reference
---
Every event with its fields. Lua plugins receive the fields as the table of the handler, see [Events](@events); native C++ plugins receive the event class with the same data as members, see [Native API: events](@native-events). The event name is the string `events.on` and `subscribeEvent` take; the class is what `EventManager::listen` receives. Damage entity fields: `e.entity` carries the entity as `eid:<id>`, with `e.entityName` and `e.entityType` beside it.

## Player

| Event | Fields (Lua) | C++ class | Cancellable |
| --- | --- | --- | --- |
| `PlayerPreLogin` | `player`, `ip`, `port`, `client_id`, `message` (writable kick reason) | `PlayerPreLoginEvent` | Yes |
| `PlayerCreation` | `ip`, `port` | `PlayerCreationEvent` | No |
| `PlayerJoin` | `player`, `message` | `PlayerJoinEvent` | Yes |
| `PlayerQuit` | `player`, `message` | `PlayerQuitEvent` | Yes |
| `PlayerChat` | `player`, `message` (writable) | `PlayerChatEvent` | Yes |
| `PlayerMove` | `player`, `fromX`, `fromY`, `fromZ`, `toX`, `toY`, `toZ` | `PlayerMoveEvent` | Yes |
| `PlayerRespawn` | `player`, `x`, `y`, `z` | `PlayerRespawnEvent` | No |
| `PlayerDeath` | `player`, `message` | `PlayerDeathEvent` | Yes |
| `PlayerGamemodeChange` | `player`, `old_gamemode`, `new_gamemode` | `PlayerGamemodeChangeEvent` | Yes |
| `PlayerInteract` | `player`, `x`, `y`, `z`, `face`, `action`, `item_id`, `item_meta`, `item_count` | `PlayerInteractEvent` | Yes |
| `PlayerInteractEntity` | `player`, `targetEid`, `targetType`, `action` | `PlayerInteractEntityEvent` | Yes |
| `PlayerItemHeld` | `player`, `slot`, `item_id`, `item_meta`, `item_count` | `PlayerItemHeldEvent` | Yes |
| `PlayerDropItem` | `player`, `item_id`, `item_meta`, `item_count` | `PlayerDropItemEvent` | Yes |
| `PlayerAnimation` | `player`, `animation`, `action` | `PlayerAnimationEvent` | Yes |
| `PlayerToggleSneak` | `player`, `sneaking` | `PlayerToggleSneakEvent` | Yes |
| `PlayerToggleSprint` | `player`, `sprinting` | `PlayerToggleSprintEvent` | Yes |
| `PlayerHungerChange` | `player`, `old_level`, `new_level` (writable), `reason` | `PlayerHungerChangeEvent` | Yes |
| `PlayerExhaust` | `player`, `amount` (writable), `cause` | `PlayerExhaustEvent` | Yes |
| `PlayerBedEnter` | `player`, `x`, `y`, `z` | `PlayerBedEnterEvent` | Yes |
| `PlayerBedLeave` | `player` | `PlayerBedLeaveEvent` | No |
| `PlayerBucket` | `player`, `bucket_id`, `bucket_meta`, `bucket_count`, `liquid_id`, `x`, `y`, `z` | `PlayerBucketEvent` | Yes |
| `PlayerBucketFill` | `player`, `bucket_id`, `bucket_meta`, `bucket_count`, `liquid_id`, `x`, `y`, `z` | `PlayerBucketFillEvent` | Yes |

`PlayerSleepInBed` is an alias for `PlayerBedEnter`. Cancelling `PlayerJoin` or `PlayerQuit` suppresses the broadcast message; the player state itself is not rolled back.

## Block

| Event | Fields (Lua) | C++ class | Cancellable |
| --- | --- | --- | --- |
| `BlockBreak` | `player`, `x`, `y`, `z`, `block_id` | `BlockBreakEvent` | Yes |
| `BlockPlace` | `player`, `x`, `y`, `z`, `block_id` | `BlockPlaceEvent` | Yes |
| `DoorToggle` | `player`, `x`, `y`, `z` | `DoorToggleEvent` | Yes |

## Entity

| Event | Fields (Lua) | C++ class | Cancellable |
| --- | --- | --- | --- |
| `EntityDamage` | `entity`, `amount` (writable), `cause`, `finalDamage`, `modifiers` (writable rates: `base`, `resistance`, `armor`, `protection`, `strength`, `weakness`) | `EntityDamageEvent` | Yes |
| `EntityDamageByEntity` | `EntityDamage` fields plus `damager` and `knockback` (writable) | `EntityDamageByEntityEvent` | Yes |
| `EntityCombustByEntity` | `entity`, `damager`, `duration` (writable) | `EntityCombustByEntityEvent` | Yes |
| `EntityEffect` | `entity`, `effectId`, `duration`, `amplifier` | `EntityEffectEvent` | Yes |
| `EntityEffectRemove` | `entity`, `effectId`, `amplifier`, `expired` | `EntityEffectRemoveEvent` | No |
| `EntityDeath` | `entity`, `entityName`, `entityType`, `cause`, `damager` | `EntityDeathEvent` | No |
| `MobAI` | `entity`, `entityName`, `entityType`, `x`, `y`, `z` | `MobAIEvent` | Yes |

`EntityDeath` fires after the lethal damage: cancel `EntityDamage` instead. Cancelling `MobAI` parks the body for the tick, without goals or movement. The effect events fire for players and for world mobs alike: `entity` carries the player name or the `eid:<id>` form, with `entityName` and `entityType` beside it for a mob. Cancelling `EntityEffect` stops the application; `EntityEffectRemove` reports the removal, and `expired` says whether the effect ran out.

## Inventory

| Event | Fields (Lua) | C++ class | Cancellable |
| --- | --- | --- | --- |
| `InventoryOpen` | `player`, `inventory` | `InventoryOpenEvent` | Yes |
| `InventoryClose` | `player`, `inventory` | `InventoryCloseEvent` | No |
| `InventoryClick` | `player`, `inventory`, `slot`, `item_id`, `item_meta`, `item_count` | `InventoryClickEvent` | Yes |

## World

| Event | Fields (Lua) | C++ class | Cancellable |
| --- | --- | --- | --- |
| `WorldLoad` | `world`, `dimension` | `WorldLoadEvent` | No |
| `WorldUnload` | `world`, `dimension` | `WorldUnloadEvent` | Yes |

## C++-only events

The rest of the event classes fire on the bus and are reachable with `EventManager::listen` from a native plugin; they have no Lua name. `PacketReceiveEvent` and `PacketSendEvent` additionally need the operator flag and the per-plugin opt-in, see [Events](@events).

| Category | Classes |
| --- | --- |
| Player | `PlayerTeleportEvent`, `PlayerItemConsumeEvent` |
| Network | `PacketReceiveEvent`, `PacketSendEvent` |
| Block | `BlockUpdateEvent`, `BlockBurnEvent`, `BlockFormEvent`, `BlockGrowEvent`, `BlockSpreadEvent`, `LeavesDecayEvent`, `SignChangeEvent` |
| Entity | `EntitySpawnEvent`, `EntityDespawnEvent`, `EntityRegainHealthEvent`, `EntityExplosionEvent`, `EntityTeleportEvent`, `EntityPortalEnterEvent`, `ProjectileLaunchEvent`, `ProjectileHitEvent` |
| Inventory | `InventoryTransactionEvent`, `InventoryPickupItemEvent`, `CraftItemEvent`, `FurnaceBurnEvent`, `FurnaceSmeltEvent` |
| World | `ChunkLoadEvent`, `ChunkUnloadEvent`, `ChunkPopulateEvent`, `WeatherChangeEvent` |
| Plugin | `PluginEnableEvent`, `PluginDisableEvent` |
