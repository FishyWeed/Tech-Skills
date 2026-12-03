# Mode: connect

Point the person's tools to the profile, so that each tool reads it at the start of a session. Every screen follows
`reference/interview.md` and starts with the tree (`reference/tree.md`).

## Rules

- These are global settings of the person's tools. Show each change before you make it, and make it only after the
  person says yes to that file. If the person says no, show the line so that they can add it themselves.
- Add one pointer line to a global file. Do not copy profile rules into it, because two copies drift apart.
- Before you change a file that exists, show its current content around the change. Keep everything else in it.
- Do not enter a password or sign in to a tool for the person.

## The pointer line

```
Before other work in a session, read `<profile>/README.md` and follow it. It holds my rules and the strictness meter.
```

Before screen CN1, read each global file in the list. If a file already points to the same `README.md`, mark that tool
"(connected)" on the screen, and do not change it again. If the file also holds a copy of profile rules, say so, and
offer to replace the copy with the pointer line.

## Screen CN1: which tools

- Breadcrumb: **Connect · question 1 of 2**
- Tree: the full tree, every file `[x]`.
- Question: "Which tools should read your profile? Pick all that you use."
- Options:
  1. Claude Code: `~/.claude/CLAUDE.md`
  2. Codex CLI: `~/.codex/AGENTS.md`
  3. Gemini CLI: `~/.gemini/GEMINI.md`
  4. Cursor: User Rules in the settings (you paste the line yourself)
  5. Skills: the environment variable `AI_PROFILE` (recommended)
  6. A chat app with no file access: a short text for its custom instructions
  7. Other: write the tool and its instruction file
  0. Back

## Screen CN2: the changes

- Breadcrumb: **Connect · question 2 of 2**
- Overview: for each picked tool, the file and the exact change:
  - Files (1, 2, 3, 7): the pointer line, and where it goes in the file. If the file does not exist, say that you will
    make it, with only the pointer line in it.
  - Cursor (4): the pointer line to paste in Settings, under Rules.
  - `AI_PROFILE` (5): the command for the person's system. Windows (PowerShell):
    `[Environment]::SetEnvironmentVariable("AI_PROFILE", "<profile>", "User")`. macOS or Linux: the line
    `export AI_PROFILE="<profile>"` in `~/.zshrc` or `~/.bashrc`. Tools started before the change do not see it.
  - Chat app (6): a text of at most 1,500 characters with the Level 5 and Level 4 rules of the profile, in their own
    words, and the line "For everything else, ask me." Say that this text is a copy, and that it does not update itself.
- Question: "Which changes should I make now?"
- Answer line: "Answer `all`, the numbers you want, or `none` (I make them myself)."

Then make the picked changes, and show the result: the file and the line that it now has. Report the changes that the
person must make themselves.
