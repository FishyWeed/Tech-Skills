# mcp: interview

The `mcp` module makes the folder `tools/MCP/`: `tools/MCP/README.md` (the list and the rules) and one file for each
server in a folder that names what it does (for example `tools/MCP/Browser/playwright.md`). A model reads it only when a task can use an
MCP server. The breadcrumb is **New › mcp · question <N> of 2**. While you build it, show only `tools/MCP/` in the tree.

## Screen N-X1: your servers

Question: "Which MCP servers do you use?"

1. Read them from my tool (for example `claude mcp list` in Claude Code): I say yes to this command (recommended)
2. I will write them: one per line, as `<name> | <what it does>`
3. Skip this module

For 1, run only the list command, and the detail command for each server (for example `claude mcp get <name>`). Do not
copy keys, tokens, headers or environment values from the output. Show the list, and ask which servers the person uses:
`all`, numbers or `none`. Put the others in the "not in use" line.

## Screen N-X2: what each one is for

For each server, show what you found (type, command or URL, scope, status) and ask: "What do you use <server> for?"

1. <a short description from the server's name or tool list> (recommended)
2. Other: write it

Then sort the servers into folders by purpose ("Browser", "Search", "Design", "Docs", "Data" or a new name), and ask:
1. Use these folders (recommended)  2. Change them.
