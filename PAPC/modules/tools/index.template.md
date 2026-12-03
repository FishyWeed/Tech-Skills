<!-- Owns: The index of tools/: which file to read for my terminal and local tools, my SDKs and my MCP servers.
Path: tools/README.md. Read: only when a task runs commands or can use my tools, an SDK or an MCP server. The base
module writes this file, and pipelines/finish.md updates it, whenever tools/ has one of its parts. Leave out the rows
of the parts that do not exist. Leave this comment out of the written file. -->
# My tools

Read only the part that the task needs.

| Part | What it holds | Read it when |
|---|---|---|
| `local.md` | My terminal on each computer, and my local tools and commands | A task runs commands or can use a local tool |
| `SDK/` | One file for each SDK, in a folder that names what it does | `develop.md` says so |
| `MCP/` | The MCP servers that I use: `MCP/README.md`, then one file for each server | A task can use an MCP server, or I ask about my servers |
