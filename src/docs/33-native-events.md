title: Native API: events
section: Plugins
path: native/events
---
Native plugins listen to the same event bus the Lua plugins use, through `getServer()->getEventManager()`. Events are typed classes under `src/event/` in the software repository; the listener receives a reference to the concrete class, so every field is readable and writable where the event allows it. See [Events](@events) for the shared rules — priorities, cancellation and the event reference.

## Listening

```cpp
#include "event/EventManager.h"
#include "event/block/BlockBreakEvent.h"

bool MyPlugin::onEnable() {
    getServer()->getEventManager()->listen<cursestone::event::block::BlockBreakEvent>(
        this,
        [](cursestone::event::block::BlockBreakEvent& e) {
            if (e.player && e.player->getPosition().x < 0) {
                e.setCancelled();
            }
        },
        cursestone::event::EventPriority::HIGH);
    return true;
}
```

| Member | Description |
| --- | --- |
| `listen<EventT>(owner, handler, priority, ignoreCancelled)` | Registers the handler for the event type and returns a registration id. `owner` is an opaque tag, usually `this`. `ignoreCancelled` keeps cancelled events away from the handler. |
| `unlisten<EventT>(id)` | Removes one registration by id. |
| `unlistenAll(owner)` | Removes every registration of the owner. |
| `listenerCount<EventT>()` | How many listeners are registered for the type. |

Listeners of a disabled plugin are removed automatically; `onDisable` only needs `unlistenAll` for handlers the plugin registered with owners other than itself.

## Priorities

`EventPriority` orders the handlers of one event: `LOWEST`, `LOW`, `NORMAL` (the default), `HIGH`, `HIGHEST` and `MONITOR`. Lower priorities run first, so higher ones have the last word on the outcome; `MONITOR` runs last and observes only.

## Cancellation

A class deriving from `Cancellable` carries `setCancelled()` and `isCancelled()`. The full cancellable and non-cancellable split per event is on [Event reference](@event-reference).

## Firing events

```cpp
auto event = getServer()->getEventManager()->fire<cursestone::event::player::PlayerChatEvent>(
    player, message);
if (event.isCancelled()) {
    return;
}
server.broadcast(event.message);
```

| Member | Description |
| --- | --- |
| `call(event)` | Dispatches a constructed event to every listener in priority order. |
| `fire<EventT>(args...)` | Constructs the event, dispatches it and returns it by value, so the caller reads back the listeners' changes. |
