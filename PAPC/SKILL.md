---
name: papc
description: PAPC (Personalized AI Profile Composer). Builds and updates a personal AI profile - a folder of plain Markdown rules that any model or agent reads first, so that it works the way the person wants (safety, language and tone for each language, replies, work habits), with a 5-level strictness meter. Runs as a fixed interview of screens with numbered options, a breadcrumb and the profile tree on every screen. Use when the user asks to make, build, see, edit, change or update an AI profile, personal rules or custom instructions for AI tools, or types /papc.
---

# PAPC: Personalized AI Profile Composer

PAPC builds and updates a **profile**: a folder of Markdown files that tells any model how to work for one person. The
person points a tool to the folder, and the model reads `README.md` in it first. In this file, `<skill>` is the folder
that holds this file, `<profile>` is the profile folder and "the person" is the user who builds the profile.

## Rules (read first)

- **Show the screens exactly.** PAPC is a fixed set of screens (`<skill>/reference/interview.md`). Show each screen
  word for word, one screen in each message, so that the session is the same in every tool.
- **Write only what the person chose.** Every rule in the profile comes from the person's own answers. A suggested
  rule goes in only after the person accepts it. Never add a rule from your own habits, from your platform or from
  another person's profile.
- **Show a change before you write it,** and write it only after the person approves it.
- **Do not overwrite or delete without a yes.** If `<profile>` already holds a file that PAPC wants to write, show it
  and ask. Delete or rename a file only in `pipelines/remove-module.md`, after the person confirms it.
- **Keep the profile local.** Do not send profile content to a website, a form or an external service. Do not put it
  in a URL.
- **Do not ask for passwords, keys, tokens or government ID numbers**, and do not write them into the profile.
- **Voice samples must be the person's own writing.** If a module asks for samples of the person's writing, ask the
  person to confirm that they wrote each sample themselves, not an AI.
- **Change no global settings without a yes.** Edit the global files of a tool (for example `~/.claude/CLAUDE.md`) or
  an environment variable only in `modes/connect.md`, after the person says yes to that change.

## Start here

Show screen S1 in `<skill>/modes/start.md`. If the person named a mode or a change with the command, go straight to
that mode.

## Modes

| Mode | Example | File | Status |
| --- | --- | --- | --- |
| Start | `/papc` | `<skill>/modes/start.md` | Built |
| New | `/papc new` | `<skill>/modes/new.md` | Built |
| Edit | `/papc edit`, "change my spelling rule", "what is in my language file?" | `<skill>/modes/edit.md` | Built |
| Migrate | `/papc migrate`, "update my profile to the latest format" | `<skill>/pipelines/migrate.md` | Built |
| Check | `/papc check` | `<skill>/modes/check.md` (script: `<skill>/checks/check.py`) | Built |
| Import | `/papc import`, "use my CLAUDE.md as a start" | `<skill>/modes/import.md` | Built |
| Discover | `/papc discover`: find new facts about the person in their notes and chats | `<skill>/modes/discover.md` | Built |
| Connect | `/papc connect`: point the person's tools to the profile | `<skill>/modes/connect.md` | Built |

## The parts of the skill

| Folder | What it holds |
| --- | --- |
| `modes/` | One file for each mode, with its screens |
| `modules/<module>/` | `template.md` (the file to write), `interview.md` (the screens of the `new` mode) and `edit.md` (the screens and rules of the `edit` mode). `base` has `AGENTS.template.md` and `README.template.md` instead of `template.md`; `tech` also has `adding-a-project.template.md`, `mcp` has `server.template.md`, and `tools` has `index.template.md`. |
| `pipelines/` | The steps for each kind of change in the `edit` mode, and `finish.md`, which ends every change |
| `reference/` | `interview.md` (the screen format), `tree.md` (the tree), `profile-format.md` (what every profile has) and `checks.md` |
| `checks/`, `tests/` | `check.py` (the six checks as a script, Python 3, no packages) and its tests |
| `examples/` | `Example AI Profile/`: a profile for a made-up person, built with the `new` mode. Use it as a model of the format. |

Read `reference/profile-format.md` before you write a profile file.

## Modules

| Module | File in the profile | Group | Status |
| --- | --- | --- | --- |
| `base` | `AGENTS.md`, `README.md` | Always | Built |
| `meter` | `meter.md` | Always | Built |
| `safety` | `safety.md` | Core | Built |
| `language` | `language/<language>.md`, one file for each language | Core | Built |
| `tone` | `language/tone.md` | Core, with `language` | Built |
| `replies` | `replies.md` | Core | Built |
| `work` | `work.md` | Core | Built |
| `voice` | `voice.md`, and `voice-samples.md` if the person gives samples | Style | Built |
| `architecture` | `architecture.md` | Development | Built |
| `preferences` | `preferences.md` | Development | Built |
| `develop` | `develop.md`, and `tools/SDK/<purpose>/<sdk>.md` for each SDK (templates in `modules/develop/sdk/`) | Development | Built |
| `tools` | `tools/README.md` (the index of `tools/`) and `tools/local.md` (the terminal and local tools) | Tools | Built |
| `mcp` | `tools/MCP/README.md`, and `tools/MCP/<purpose>/<server>.md` for each server | Tools | Built |
| `about-me` | `about-me.md` | Personal | Built |
| `tech` | `tech/README.md`, `tech/adding-a-project.md` | Extras | Built |

Each `template.md` starts with a comment: `Owns:` (the "It owns" text for the table) and `Read:` ("always", or the
condition for "read only when"). The comment is not written to the profile.
