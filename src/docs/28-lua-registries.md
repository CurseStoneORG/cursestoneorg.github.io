title: Lua API: registries
section: Plugins
path: lua/registries
---
The `registries` global adds content the server does not ship: entity types, items and effects. Everything here is trusted-only, because a registration changes the game for the whole server: mark the plugin `trusted: true` in the manifest, see [Overview](@plugins).

Every registration is owned by the plugin that made it: a `/plugins reload` or a server shutdown retires the entries of a disabled plugin. Registering is one-time work for `onEnable`, and collisions return `false` instead of throwing.

## Functions

| Function | Description |
| --- | --- |
| `registries.registerEntity(id, name, aliases, maxHealth)` | Registers a mob type. `aliases` is a table of alternative names, `maxHealth` defaults to `20`. Returns `false` when the id, the name or an alias collides with a built-in or another plugin's registration. |
| `registries.registerItem(id)` | Registers a custom item id, `1..65535`; the item answers to `player.giveItem` and the inventory calls. Returns `false` when the id is out of range. |
| `registries.registerEffect(id, name)` | Registers a custom effect id; the vanilla ids stay reserved. |
| `registries.enablePacketHooks()` | Arms the packet hooks for this plugin. Refused while the operator has not enabled `settings.plugin-packet-hooks` in `cursestone.yml`, see [Events](@events). |

```lua
function M.onEnable()
    local ok = registries.registerEntity(1200, "guard", {"castle_guard"}, 30)
    if not ok then
        log.warn("guard entity type is taken")
        return
    end
    registries.registerItem(4000)
    registries.registerEffect(200, "poison_cloud")
end
```

A registered entity type spawns with `world:spawnEntity` by name, alias or id, see [Worlds and entities](@lua-worlds). The counts behind the `/status` entity meter include these bodies as plugin entities.

## What stays native

World generators and crafting recipes need C++ factories and constructors, so they are reachable only from native plugins through the same registries, see [Registries and services](@native-registries). Both surfaces write into one shared registry: a generator registered by a native plugin serves `server.loadWorld` for every world on the server, whatever plugin loads it.
