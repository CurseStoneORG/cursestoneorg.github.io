title: Native API: registries
section: Plugins
path: native/registries
---
`cs::registries`, declared in `cursestone/Registries.h`, is the surface that adds content the server does not ship: entity types, items, blocks, commands, recipes, generators and effects. The core consults every registry as it runs: entity lookups resolve plugin types, the generator registry feeds `Server::loadWorld`, crafting matches plugin recipes, and `Item::get` and `Block::get` answer with plugin registrations.

Every call takes the registering `cs::Plugin*`. Entity types, effects, generators, commands and packet-hook arming are retired when the plugin is disabled or reloaded; item and block ids survive a reload, first match wins.

## Entities

```cpp
#include "cursestone/Registries.h"

bool ok = cs::registries::registerEntityType(
    this, 1200, "guard", {"castle_guard"}, 30.0f);
```

| Function | Description |
| --- | --- |
| `registerEntityType(plugin, id, name, aliases, maxHealth)` | Registers a mob type. `false` when the id, the name or an alias collides with a built-in or another plugin's registration. |
| `registerEntityType(plugin, id, name, aliases, maxHealth, factory, kind)` | Registers a plugin-built type: every spawn of `id` constructs through `factory` and the body is presented on the wire with `kind`. The factory type despawns all its live entities when the plugin disables. |

`EntityFactory` is `std::function<std::shared_ptr<Entity>(World*)>`; the plugin owns the subclass, the core owns the spawn, damage and despawn flow. `EntityWireKind` picks how the client sees the body: `Mob` rides the plain add-entity shape, `HumanNpc` rides the player-list face and renders as a nametagged human, `Item` rides the dropped-item shape.

## Items, blocks, recipes and generators

| Function | Description |
| --- | --- |
| `registerItem(plugin, std::unique_ptr<Item>)` | Registers a custom item; `Item::get(id)` answers from then on. |
| `registerBlock(plugin, std::unique_ptr<Block>)` | Registers a custom block; `Block::get(id)` answers from then on. |
| `registerRecipe(plugin, std::unique_ptr<Recipe>)` | Appends a crafting recipe to every match call. |
| `registerGenerator(plugin, name, factory)` | Registers a world generator name for `Server::loadWorld`. `GeneratorFactory` builds one fresh generator per call. |
| `registerEffect(plugin, id, name)` | Registers a custom effect id; the vanilla ids stay reserved. |
| `isValidEffectId(id)` | True for the vanilla ids and every registered custom id. |

## The effect catalog

`cs::effects`, declared in `cursestone/Effects.h`, reads the effect ids and builds effect instances for `Living::addEffect` and `World::addMobEffect`:

| Function | Description |
| --- | --- |
| `effects.info(id, out)` | Fills the `EffectInfo` (`id`, `name`, `color`, `bad`, `instant`, `custom`) when the id is known; `true` for the vanilla ids and every registered custom id. |
| `effects.list()` | Every known effect, vanilla ids first. |
| `effects.create(id, durationTicks, amplifier)` | A validated effect, or null for an unknown id or a non-positive duration. The duration clamps to 20,000,000 ticks and the amplifier to `0..255`. |

Custom effects carry no gameplay of their own: the server stores, syncs and expires them like any other effect, and the plugin drives what they do from `EntityEffectEvent` and `EntityEffectRemoveEvent`, see [Native API: events](@native-events).

## Commands

```cpp
cs::registries::registerCommand(this, std::make_unique<MyCommand>());
```

The command is a `cursestone::Command` subclass. The core wraps it so `/plugins reload` and shutdown remove it before the plugin library closes. Registration fails when the map is missing or the name is taken.

## Packet hooks

| Function | Description |
| --- | --- |
| `enablePacketHooks(plugin)` | Opts the plugin into the `PacketReceive` and `PacketSend` events. Refused while the operator has not enabled `settings.plugin-packet-hooks` in `cursestone.yml`; undone when the plugin disables. |
| `packetHooksArmed()` | Whether the flag is currently enabled. |

See [Events](@events) for the listener side.

## Cross-plugin services

A plugin can export a named service that any other plugin looks up: a type-erased `shared_ptr` the caller casts.

```cpp
cs::registries::registerService(this, "economy", std::make_shared<EconomyService>());

auto economy = cs::registries::getServiceAs<EconomyService>("economy");
if (economy) {
    economy->deposit(player, 100);
}
```

| Function | Description |
| --- | --- |
| `registerService(plugin, name, service)` | Exports the service; `false` when the name is taken, case-insensitive. |
| `getService(name)` | The type-erased service, or null when no plugin exports it. Services die with their owning plugin. |
| `getServiceAs<T>(name)` | `getService` plus the cast, null when absent. |
