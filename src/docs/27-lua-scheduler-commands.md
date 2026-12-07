title: Lua API: scheduler and commands
section: Plugins
path: lua/scheduler-commands
---
The scheduler runs tasks on the main server thread, and the `commands` global registers chat commands and aliases. Both are documented here because plugins use them together: a command collects the input, the scheduler spreads the work over ticks.

## scheduler

| Function | Description |
| --- | --- |
| `scheduler.later(ticks, fn)` | Runs `fn` once after `ticks` server ticks and returns the task id. |
| `scheduler.every(ticks, fn)` | Runs `fn` every `ticks` server ticks and returns the task id. |
| `scheduler.cancel(id)` | Cancels a task; harmless for an unknown or finished id. |

```lua
local id = scheduler.every(20, function()
    for _, name in ipairs(server.players()) do
        player.message(name, "Remember to eat")
    end
end)

scheduler.later(6000, function()
    scheduler.cancel(id)
end)
```

Tasks are dropped automatically when the plugin is disabled or reloaded, so `onDisable` does not need to cancel them.

## commands.register

```lua
commands.register(name, options, fn)
```

`options` is an optional table:

| Key | Description |
| --- | --- |
| `description` | The one-line text `/help` shows. |
| `usage` | The usage line, for example `"/home <name>"`. |
| `override` | `true` takes over an existing command, including a built-in one; the original returns when the plugin is disabled or reloaded. |
| `permission` | Who may run it: `"default"`, `"all"`, `"public"` or no key means everyone; `"op"` or `"admin"` means operators and the console; any other string is a custom node that operators, the console and players granted through `player.setPermission` hold. |

The callback receives two arguments: `sender`, a table with `name`, `isConsole` and `isOp`, and `args`, the list of typed argument strings without the command name. Returns `true` when registered, `false` when the name was taken.

```lua
commands.register("heal", {
    description = "Heal yourself",
    usage = "/heal",
    permission = "op",
}, function(sender, args)
    player.setHealth(sender.name, 20)
    commands.reply(sender, "Healed")
end)

commands.register("goto", { usage = "/goto <player>" }, function(sender, args)
    local target = args[1]
    if not target or not server.getPlayer(target) then
        commands.reply(sender, "Usage: /goto <player>")
        return
    end
    local x, y, z = player.getPosition(target)
    player.teleport(sender.name, x, y, z)
end)
```

The callback runs on the main thread, one tick after the invocation.

## Aliases and replies

| Function | Description |
| --- | --- |
| `commands.registerAlias(alias, target)` | Typing `/alias` dispatches `/target`; `target` may carry fixed arguments and the typed ones are appended. The target command's permission still gates the call. Returns `false` when the name was taken, empty or self-targeted. |
| `commands.unregisterAlias(alias)` | Removes one alias of this plugin; `false` when it did not exist. Aliases of the software and of other plugins cannot be dropped from here. |
| `commands.reply(sender, msg)` | Answers whoever ran the command: chat for a player, the server log for the console. The `sender` table comes from the command callback. |

```lua
commands.registerAlias("spawn", "tp world spawn")
commands.registerAlias("gmc", "gamemode 1")
```

An alias dies with its plugin, and it may point at a command that a plugin registers later.
