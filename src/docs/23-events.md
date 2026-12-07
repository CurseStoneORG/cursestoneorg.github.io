title: Events
section: Plugins
path: plugin/events
---
Events let a plugin react to what happens on the server. Every kind of plugin listens on the same bus: Lua plugins with `events.on`, native C++ plugins with `EventManager::listen` (see [Native API: events](@native-events)) and C plugins with `subscribeEvent` (see [Native API: C ABI](@native-c-api)). The full list with the fields of every event is on [Event reference](@event-reference).

## Listening from Lua

```lua
events.on("PlayerJoin", function(e)
    log.info(e.player .. " joined")
end)
```

`events.on(name, fn, priority, ignoreCancelled)` registers the handler. The event arrives as a table whose fields depend on the event, see [Event reference](@event-reference). Both extra arguments are optional: `priority` is one of the priority names below, and `ignoreCancelled` keeps cancelled events away from the handler when `true`. Listeners are removed automatically when the plugin is disabled or reloaded.

A cancellable event carries `e.cancel()`:

```lua
events.on("BlockPlace", function(e)
    if e.y > 200 then
        e.cancel()
    end
end)
```

Some fields are writable and the server applies them after the handler returns: `e.message` on the chat events, `e.amount` and `e.modifiers` on the damage events, `e.knockback` on `EntityDamageByEntity`, `e.duration` on `EntityCombustByEntity`, `e.new_level` on `PlayerHungerChange`, `e.amount` on `PlayerExhaust` and the kick `e.message` on `PlayerPreLogin`.

## Custom events

A name that is not a server event registers a plugin-defined event. Firing it calls every handler registered under that name, in the same plugin and in registration order:

```lua
events.on("arena-start", function(e)
    player.message(e.player, "Fight!")
end)

events.fire("arena-start", { player = "Steve" })
```

The table is passed by reference, so changes a handler makes are visible down the chain. Custom events stay inside the plugin's own Lua state.

## Damage causes

The damage events carry `e.cause` as a lowercase name (`"fall"`, `"entity_attack"`, `"lava"`, ...) and `events.CAUSE` holds the matching constants, for example `events.CAUSE.FALL`: `CUSTOM`, `ENTITY_ATTACK`, `CONTACT`, `FALL`, `LAVA`, `FIRE`, `FIRE_TICK`, `DROWNING`, `CACTUS`, `STARVATION`, `VOID`, `PROJECTILE`.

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

A cancellable event can be cancelled by a listener, which stops the action. When a plugin cancels a block edit, the server tells the client the real state of the block so it does not desync. The cancellable split per event is on [Event reference](@event-reference).

## Packet events

`PacketReceive` and `PacketSend` expose network traffic to native plugins: one fires before the server applies an incoming packet, the other before a packet is sent to a player, and cancelling either drops that packet. They are off by default: enable `settings.plugin-packet-hooks` in `cursestone.yml`, and the plugin must also opt in at runtime with `cs::registries::enablePacketHooks`, see [Native API: registries](@native-registries). A listener registered without the opt-in never fires; Lua plugins have no packet events, see [Event reference](@event-reference).
