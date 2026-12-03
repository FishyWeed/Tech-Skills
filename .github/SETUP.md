# Set up Tech-Skills (for AI agents)

This file is for an AI agent that sets up the skills of this repository for a user. Follow the steps in order. Ask one
question at a time, with numbered options, and mark the recommended option. The user answers with a number, several
numbers or their own words.

## Rules (read first)

- **Ask before each change outside the folder of the skills:** a copy into the skills folder of a tool, a change to a
  global instruction file (for example `~/.claude/CLAUDE.md`) or an environment variable. Show the exact change first.
- **Do not enter, ask for or store a password, a key or a token.** If a step needs a sign-in, the user does it.
- **Do not change a file that the user has unless the user says yes.** If a target folder exists, show what is in it
  and ask.
- **Use one terminal for all commands** (on Windows: PowerShell; on macOS: zsh; on Linux: bash), unless the user picks
  another one in step 1.
- **Each skill has its own `SETUP.md`.** Follow it for that skill. This file only gives the order.

## Step 1: check the computer

Find the operating system, and check these tools. Tell the user what you found, and which skills need what is missing.

| Tool | Needed by |
| --- | --- |
| Git | All skills (to get them) |
| Python 3 | CTX-PLINE, and the check script of PAPC |
| Node.js 18 or later, Microsoft Edge | DocPC |
| Microsoft Word and Excel (Windows) | DocPC (some steps work without them) |
| A POSIX shell (Git Bash on Windows) | TidyLint, for its search commands |

Then ask: "Which terminal should I use for the commands?" 1. <the default terminal of this system> (recommended)
2. Other: write it.

## Step 2: get the skills

Ask: "Where should I put the skills?"

1. A new folder `Tech-Skills` in your home folder (recommended)
2. Other: write the path

Then run `git clone https://github.com/FishyWeed/Tech-Skills.git <folder>`.

## Step 3: choose the skills

Ask: "Which skills do you want? The AI profile is the base, so set it up first."

1. PAPC: your AI profile, the base that every tool and skill reads first (recommended)
2. CTX-PLINE: the memory of each project, across sessions and tools (recommended)
3. TidyLint: cleans up code with no change in behavior (when you write code)
4. DocPC: builds assignment documents from source files (Windows with Word and Excel)

The user can pick several (for example `1,2`). Keep the order of the list.

## Step 4: install the chosen skills

For each skill, in the order of the list, follow the "Install" part of its `SETUP.md` (or its `README.md`):

| Skill | Install folder in Claude Code | Other tools |
| --- | --- | --- |
| PAPC | `~/.claude/skills/papc/` | Tell the agent to read `PAPC/AGENTS.md` |
| CTX-PLINE | `~/.claude/skills/ctx-pline/` | Tell the agent to read `CTX-PLINE/README.md` |
| TidyLint | `~/.claude/skills/tidylint/` | Tell the agent to read `TidyLint/AGENTS.md` |
| DocPC | `~/.claude/skills/docpc/`, then `npm install` in it | Tell the agent to read `DocPC/AGENTS.md` |

Ask before each copy: "1. Copy <skill> to <folder> (recommended)  2. Skip it".

## Step 5: build the AI profile (PAPC)

If the user picked PAPC, start it now (`/papc` in Claude Code, or follow `PAPC/SKILL.md`):

- If the user has no profile: the `new` mode builds one, screen by screen.
- If the user has rules already (`CLAUDE.md`, `AGENTS.md`, editor rules or custom instructions): offer the `import`
  mode.
- Then offer the `connect` mode: it sets `AI_PROFILE` and points the user's tools to the profile, after a yes for each
  change. The other skills find the profile through `AI_PROFILE`.

## Step 6: finish

1. If the user picked CTX-PLINE and works in a project now, offer to add memory to it (`CTX-PLINE/SETUP.md`,
   "Add memory to a project").
2. Show what you installed and where, what you changed outside the skills folder, and what was skipped.
3. Tell the user how to start each skill, for example `/papc`, `/tidylint` or `/docpc` in Claude Code.
