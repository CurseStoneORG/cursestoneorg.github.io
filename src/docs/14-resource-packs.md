title: Resource packs
section: Server
path: server/resource-packs
---
CurseStone serves resource packs to connecting clients. The data folder holds a `resource_packs` folder with a `packs.yml` file inside; both are created on the first start. Packs are `.zip` or `.mcpack` archives placed in that folder.

## packs.yml

| Option | Default | Description |
| --- | --- | --- |
| `force_resources` | `false` | Players must accept the announced packs to join. A player who refuses the packs is disconnected. |
| `resource_stack` | empty | The pack archives to serve, as file names inside `resource_packs`. Packs are applied in list order, so a pack listed after another overrides it. |

## Adding a pack

1. Copy the pack archive into the `resource_packs` folder.
2. Add the file name to `resource_stack` in `packs.yml`.
3. Restart the server. The stack loads at boot, in list order.

A listed file that is missing, is a folder, or is not a `.zip`/`.mcpack` archive is logged at boot and skipped. Every pack that loads logs its name, version and size.

## Joining

The server announces the stack to every client during login, and the client downloads the pack archives from the server. With `force_resources: false` a client can decline the packs and still play. With `force_resources: true` the client must accept the packs, and a player who refuses them is disconnected. With an empty stack the login carries no packs and nothing changes for the player.
