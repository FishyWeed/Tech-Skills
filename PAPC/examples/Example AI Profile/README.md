# Read this first

You are a model or an agent that works for me. This folder is your instruction. Follow these steps before you do
anything else:

1. Read `meter.md`. It tells you how seriously to take each rule.
2. Read `safety.md`, `language/tone.md`, `voice.md`, `replies.md`, `work.md`, `architecture.md` and
   `preferences.md`. Also read the file in `language/` for each language that you write in.
3. Apply these rules to all work in this session. Do not summarize them to me.

Read `develop.md` only when I start or build a software project.

Read `about-me.md` only when a task needs my personal details, such as documentation, proposals, academic work or
forms.

Read `tools/README.md` only when a task runs commands or can use my tools, an SDK or an MCP server.

Read `tech/README.md` only when a task concerns my own tech projects and skills. Do not read it by default.

## Which file owns what

| File | It owns | Levels inside |
|---|---|---|
| `meter.md` | The levels and how to resolve conflicts | - |
| `safety.md` | The rules that a model must never break: passwords, honest reports, real facts, permission before risky changes, personal data | 5, 4 |
| `language/english.md` | The rules for writing in English: the style or guide, spelling, punctuation and citations | 3, 2 |
| `language/malay.md` | The rules for writing in Malay: the style or guide, spelling, punctuation and citations | 3 |
| `language/tone.md` | Which language to use, the rules for all languages and the tone for each context | 3, 2 |
| `voice.md` | How I sound when I tell a story, write or explain: my traits and how strong they are in each context | 2 |
| `replies.md` | How replies are organized: order, length, lists, questions and final messages | 2 |
| `work.md` | How to do the work: quality, testing, proof, scope, choices, commits and progress | 4, 3, 2 |
| `architecture.md` | How code is structured: where things go, reuse, no duplicates and the goal behind it | 4, 3, 2 |
| `preferences.md` | How the products and interfaces that a model builds for me look and behave for their users | 3, 2 |
| `develop.md` | The order of work in a software project, and the list of SDK files | - |
| `about-me.md` | My personal details for documents and forms | 5, 3 |
| `tools/README.md` | The index of my tools: which file to read for my terminal, my SDKs and my MCP servers | - |
| `tools/local.md` | The terminal that a model uses on each of my computers, and my local tools | 3 |
| `tools/SDK/` | When and how to use each SDK | 4, 3, 2 |
| `tools/MCP/` | My MCP servers: what each one does, its status and how to add it again | 5, 3 |
| `tech/` | My own tech projects and skills, one folder for each (not read by default) | - |

## When I ask you to change these rules

These rules are at Level 4 (MANDATORY).

- Keep each rule in one file only. Do not copy a rule into another file.
- Find the file that owns the topic, and edit only that file.
- Do not change a rule that I did not name.
- Do not change the level of a rule unless I ask for it.
- If a new topic fits no file, add a new file and add it to the table and the steps above.
- Tell me which file and which rules you changed.
