# Mode: edit

See or update a profile that exists. The person moves down a fixed path of screens, for example:

```
Update  ->  language  ->  English  ->  Spelling  ->  the new choice  ->  the change before and after
(E2)        (L1)          (L2)         (part)        (question)          (finish)
```

Use this mode when the person says that they want to see, edit, change, update, fix, add or remove something in their
profile. Every screen follows `reference/interview.md` and starts with the tree (`reference/tree.md`).

If the request already names the path (for example "change my English spelling to British"), skip the screens that it
answers and show the first screen that still needs an answer. Say the path in one line first, for example
"**Update › language › English › Spelling**".

## Screen E1: where is the profile

Show this screen only if `modes/start.md` did not find a profile.

- Breadcrumb: **Update**
- Tree: none.
- Question: "Where is your profile?"
- Options: 1. The current folder  2. Other: write the path  0. Back
- Look in the environment variable `AI_PROFILE` before you show this screen. If it names a profile, use it and skip
  this screen.
- If the folder has no `README.md` with a "Which file owns what" table, say "This folder is not a profile." and offer:
  1. Build a new profile (`modes/new.md`)  2. Write another path  0. Back.

## Screen E2: what to update

- Breadcrumb: **Update**
- Tree: the full tree of the profile, with every file `[x]`.
- Question: "What do you want to see or update?"
- Options: one option for each module of the profile, in the order of the tree, as "`<file or folder>`: <what it
  owns>". A folder (for example `language/`) is one option. Leave out `AGENTS.md`. Then, with the next numbers:
  "Add a module" and "Remove a module". Then 0. Back.
- Answer line: "Answer with a number."

| Answer | Next |
| --- | --- |
| `README.md` | Screen BS1 (`modules/base/edit.md`) |
| `meter.md` | Screen MT1 (`modules/meter/edit.md`) |
| `safety.md` | Screen SF1 (`modules/safety/edit.md`) |
| `language/`, or one `language.md` | Screen L1, or L2 for one `language.md` (`modules/language/edit.md`) |
| `replies.md` | Screen RP1 (`modules/replies/edit.md`) |
| `work.md` | Screen WK1 (`modules/work/edit.md`) |
| `voice.md`, `voice-samples.md` | Screen VC1 (`modules/voice/edit.md`) |
| `architecture.md` | Screen AR1 (`modules/architecture/edit.md`) |
| `preferences.md` | Screen PF1 (`modules/preferences/edit.md`) |
| `develop.md` | Screen DV1 (`modules/develop/edit.md`) |
| `tools/` (local tools, SDKs, MCP servers), or an old `tools.md`, `SDK/` or `MCP/` | Screen TL1 (`modules/tools/edit.md`) |
| `about-me.md` | Screen AM1 (`modules/about-me/edit.md`) |
| `tech/` | Screen TC1 (`modules/tech/edit.md`) |
| Any other file or folder (a module of the person's own) | Screen G1 |
| Add a module | `pipelines/add-module.md` |
| Remove a module | `pipelines/remove-module.md` |

## Screen G1: a module of the person's own

PAPC has no screens of its own for this module. Show the rules as they are.

- Breadcrumb: **Update › <file or folder>**
- Tree: the full tree, with the file marked `[?]`. For a folder, show only that folder.
- Overview: "What is built in <file>:", then:
  - It owns: <the "It owns" text from `README.md`>
  - Read: <"every session", or the condition from `README.md`>
  - Rules: <the number of rules at each level>
- Question: "What do you want to change?"
- Options: the common options of a module screen (see "Module screens").

## Module screens

Each module defines its own screens in `modules/<module>/edit.md`. A module screen shows an overview of what is built
in that part, then lists the parts that can change, each with "(now: <current choice>)". Every module screen also
has these options, after its parts:

- "Change one of the rules (wording, level, remove or move)": go to screen R1.
- "Add a rule of my own": `pipelines/add-rule.md`.
- 0. Back

Number the common options after the parts, with no gap (for example parts 1 to 5, then 6 and 7, then 0). A part
option runs `pipelines/redo-module.md` for that part only.

## Screen R1: which rule

- Breadcrumb: the path so far, then **› Rules**
- Tree: the same tree as the screen before, with the file marked `[~]`.
- Question: "Which rule?"
- Options: the rules of the file as a numbered list, grouped by level: "[Level <N>] <rule>". Then 0. Back.
- Answer line: "Answer with a number, or several numbers (`1,3`)."

## Screen R2: what to do with the rule

- Breadcrumb: the path so far, then **› Rule <number>**
- Tree: the same tree as R1.
- Overview: the picked rules, with their levels.
- Question: "What do you want to do with it?"
- Options:
  1. Change the wording (`pipelines/change-rule.md`)
  2. Change the level (`pipelines/change-level.md`)
  3. Move it to another file (`pipelines/remove-rule.md`, then `pipelines/add-rule.md`)
  4. Remove it (`pipelines/remove-rule.md`)
  0. Back

## After each change

Every pipeline that changes a file ends with `pipelines/finish.md`. Then show screen E9.

## Screen E9: anything else

- Breadcrumb: **Update › Done**
- Tree: the full tree, every file `[x]`.
- Question: "Do you want to update something else?"
- Options: 1. Yes: show the list again (screen E2)  2. No, I am done (recommended)
