title: Native API: C ABI
section: Plugins
path: native/c-api
---
`cursestone/cursestone_api.h` is the plain-C plugin surface: no C++ types, no classes and no exceptions cross the boundary, so a plugin built by any compiler in any runtime configuration loads. It lives in the same shared library file as the C++ SDK path, and a library exporting both entries runs on the C path. The server stamps a versioned function table, the plugin fills lifecycle callbacks — that is the whole handshake.

## Entry point

```c
#include <cursestone/cursestone_api.h>

static const CsServerApi* g_api;

static int onLoad(CsPlugin* plugin) {
    g_api->logInfo(plugin, "loaded");
    return 1;
}

static int onEnable(CsPlugin* plugin) {
    (void)plugin;
    return 1;
}

static void onDisable(CsPlugin* plugin) {
    (void)plugin;
}

CURSESTONE_PLUGIN_EXPORT int cursestone_plugin_entry(
    const CsServerApi* api, CsPlugin* plugin, CsPluginCallbacks* cb) {
    if (api->versionMajor != CURSESTONE_C_API_MAJOR) {
        return 0;
    }
    g_api = api;
    cb->size = sizeof(CsPluginCallbacks);
    cb->onLoad = onLoad;
    cb->onEnable = onEnable;
    cb->onDisable = onDisable;
    cb->userData = NULL;
    return 1;
}
```

The entry point runs once after the library is opened. It compares `api->versionMajor` against `CURSESTONE_C_API_MAJOR` and returns `0` on a mismatch, which makes the server refuse the load with a diagnostic naming both versions; otherwise it fills `CsPluginCallbacks` — every hook may stay `NULL` — and returns `1`. `CURSESTONE_PLUGIN_EXPORT` on the two entry symbols is required: plugin builds compile with hidden visibility.

## Metadata

The optional `cursestone_plugin_info()` export declares name, version, author and the dependency lists. The loader reads it before any plugin code runs; its `CsPluginInfo` carries a `size` field and the loader reads a member only when the size covers it.

## The function table

`CsServerApi` is append-only: fields are never removed or reordered, and a plugin that uses a newer field guards with the table size:

```c
if (api->size > offsetof(CsServerApi, someNewerField)) {
    api->someNewerField(...);
}
```

Everything runs on the main server thread, command callbacks one tick after the invocation.

| Group | Functions |
| --- | --- |
| Logging and misc | `logInfo`, `logWarn`, `logError`, `dataFolder`, `broadcast` |
| Players | `findPlayer`, `playerCount`, `listPlayers`, `playerName`, `playerMessage`, `playerKick`, `playerTeleport`, `playerPosition`, `playerHealth`, `playerIsOp`, `playerHasPermission` |
| Worlds | `defaultWorld`, `findWorld`, `worldName`, `worldGetBlock`, `worldSetBlock` |
| Events | `subscribeEvent`, `eventCancel`, `eventIsCancelled` |
| Commands | `registerCommand`, `commandReply` |
| Scheduler | `scheduleLater`, `scheduleEvery`, `cancelTask` |

`worldGetBlock` returns the block id, `0` outside loaded chunks; `worldSetBlock` writes id and metadata. `registerCommand` takes a lowercase name without the slash and a callback that receives the sender and the argument string; `commandReply` answers the invoker, chat for a player and the log for the console.

## Events

```c
g_api->subscribeEvent(plugin, "PlayerChat", CS_PRIORITY_NORMAL, 0, on_chat, NULL);
```

`subscribeEvent` takes the event name, a `CS_PRIORITY_*` value, the `ignoreCancelled` flag, the callback and an opaque user pointer, and returns the subscription id. The accepted names are `PlayerJoin`, `PlayerQuit`, `PlayerChat`, `BlockBreak`, `BlockPlace` and `EntityDamage`; an unknown name returns `0`. The callback receives a `CsEvent*` valid only for that call, and `eventCancel` cancels the cancellable ones. The broader event set, with fields and cancellation rules, is reachable from C++ through the facade, see [Native API: events](@native-events).

## Handles

`CsPlayer`, `CsWorld` and `CsEntity` are opaque, generation-stamped handles — never bare object pointers. When the backing object dies, every handle handed out before that moment expires: the next call through it returns `0`, `NULL` or an empty string instead of touching freed memory. `CsEvent*` is dispatch-scoped and `CsCommandSender*` invocation-scoped; `CsPlugin*` stays valid from entry until disable. Handles are owned by the plugin that received them and expire when it disables.
