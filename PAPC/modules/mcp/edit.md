# mcp: edit

## Screen MC1: MCP servers

- Breadcrumb: **Update › MCP**
- Tree: `tools/MCP/` only, every file `[x]`.
- Overview: "Your MCP servers:", then one line for each server: <server>: <what it does> (<status>).
- Question: "What do you want to do?"
- Options:
  1. Check the status of all servers again (N-X1, option 1)
  2. Add a server (N-X1 and N-X2, for the new servers only)
  3. Change a server's file: show the servers as options
  4. Remove a server: show the servers as options, then `pipelines/remove-module.md` for its file
  0. Back

## Rules for changes

- Never write a key, a token, a header value or a password into a file.
- When a server is added, changed or removed, update the table in `tools/MCP/README.md` and its "Checked on" date.
