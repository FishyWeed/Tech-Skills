# Mode: start

This is the first screen when the skill runs. If the person named a mode or a change with the command (for example
`/papc edit` or "change my spelling rule"), skip this screen and go to that mode.

## Find a profile

Before you show the screen, look for a profile: a folder with a `README.md` that has a "Which file owns what" table.
Look in this order: the folder that the person named, the folder in the environment variable `AI_PROFILE`, then the
current folder.

## Screen S1: start

- Breadcrumb: **PAPC**
- Tree: if you found a profile, its full tree with every file `[x]`. If not, the tree of a new profile with the
  recommended files marked `[ ]` (`modes/new.md`, screen N3).
- Overview: "PAPC builds and updates your AI profile: a folder of rules that any AI model reads first."
- Question: "What do you want to do?"
- Options:
  1. Build a new profile (recommended if no profile was found)
  2. See or update my profile (recommended if a profile was found)
  3. Migrate my profile to the latest format (recommended instead of 2 if the profile has an old part, for example
     one `language.md` file instead of the `language/` folder)
  4. Check my profile
  5. Import rules that I already have (from `CLAUDE.md`, `AGENTS.md`, editor rules or custom instructions)
  6. Find new things about me in my notes and chats
  7. Connect my tools to my profile
  0. Stop
- Answer line: "Answer with a number."

| Answer | Next |
| --- | --- |
| 1 | `modes/new.md` |
| 2 | `modes/edit.md` |
| 3 | `pipelines/migrate.md` |
| 4 | `modes/check.md` |
| 5 | `modes/import.md` |
| 6 | `modes/discover.md` |
| 7 | `modes/connect.md` |
| 0 | Stop. |
