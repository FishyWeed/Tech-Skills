# tools: edit

## Screen TL1: tools

- Breadcrumb: **Update › tools**
- Tree: `tools/` only, every file `[x]`.
- Overview: "What is in tools:", then:
  - Terminal: <the default terminal for each operating system, or "not set">
  - Local tools: <the tool names, or "none">
  - SDKs: <the SDK files, or "none">
  - MCP servers: <the servers, or "none">
- Question: "What do you want to see or change?"
- Options:
  1. My terminal (N-O1)
  2. My local tools: add, change or remove a tool (N-O2)
  3. My SDKs: screen DV1 (`modules/develop/edit.md`)
  4. My MCP servers: screen MC1 (`modules/mcp/edit.md`)
  0. Back

If the profile still has an old `tools.md`, `SDK/` or `MCP/` in its root, say so, and offer `pipelines/migrate.md`.

## Rules for changes

- Keep one default terminal for each operating system. The other terminals are only for the jobs that the person
  named.
- Do not run a command to test it unless the person asks.
- Never write a password, a key or a token into a command.
- When a part of `tools/` is added or removed, update `tools/README.md` (`pipelines/finish.md`).
