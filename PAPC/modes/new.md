# Mode: new

Build a profile from zero, as a fixed set of screens. Every screen follows `reference/interview.md` and starts with
the tree from `reference/tree.md`.

## Screen N1: where

- Breadcrumb: **New › where · question 1 of 3**
- Tree: none yet.
- Overview: "PAPC will make a folder of rules that any AI model reads first, so that it works the way you want. It
  takes about 10 to 20 minutes, and you can stop at any time."
- Question: "Where should I make your profile?"
- Options:
  1. A new folder `My AI Profile` in your documents folder (recommended)
  2. A new folder in the current folder
  3. Other: write a path
  0. Back

Before the next screen:

- If you cannot write files (for example in a chat with no file access), say so. Then continue, and show each
  finished file as a block that the person can save.
- If the folder exists and is not empty, show what is in it, and ask: 1. Use another folder (recommended)  2. Add new
  files only, and never change the files that exist. Never overwrite.
- If the folder is inside a git repository, say in a full sentence: "This folder is in a git repository, so a push can
  make your personal rules public."

## Screen N2: language of the profile files

- Breadcrumb: **New › profile language · question 2 of 3**
- Tree: the profile folder name only.
- Question: "Which language should the rule files be written in?"
- Options:
  1. English (recommended): every AI model follows English rules well
  2. Other: write the language
  0. Back

This is the language of the rule files only. The languages that the person writes in come later, in the `language`
module.

## Screen N3: modules

- Breadcrumb: **New › modules · question 3 of 3**
- Tree: the full tree with the recommended files marked `[ ]`.
- Overview: "`AGENTS.md`, `README.md` and `meter.md` are always in your profile."
- Question: "Which parts do you want in your profile?"
- Options:
  1. `safety.md`: rules that an AI must never break (recommended)
  2. `language/`: how you write in each language, and your tone in each context (recommended)
  3. `replies.md`: how replies look (recommended)
  4. `work.md`: how an AI should do the work (recommended)
  5. `voice.md`: how you sound when you tell a story or write to people
  6. `architecture.md`: how your code is structured
  7. `preferences.md`: how the products that an AI builds for you look and behave
  8. `develop.md` and `tools/SDK/`: the order of work in a software project, and the SDKs to think about
  9. `tools/local.md`: your terminal and the tools on your computer that an AI can use (recommended)
  10. `tools/MCP/`: the MCP servers that you use
  11. `about-me.md`: your details for documents and forms
  12. `tech/`: your own tech projects and skills
  0. Back
- Answer line: "Answer with the numbers you want (`1,2,3,4`), or `all`. You can add more parts later."

Then show the full tree with every chosen file marked `[ ]`.

## Build each module

Build the modules in this order: `meter`, `safety`, `language` (the language files, then `tone`), `voice`, `replies`,
`work`, `architecture`, `preferences`, `develop`, `tools`, `mcp`, `about-me`, `tech` and `base` last. Leave out the modules
that the person did not choose.

For each module:

1. Read the module's `template.md` and `interview.md` in `modules/<module>/`.
2. Mark its file `[>]` in the tree. For a folder module (`language/`), show only that folder in the tree until the
   folder is finished.
3. Show the screens of `interview.md`, one at a time.
4. Fill the template with the answers. Leave out the level headings that have no rules.
5. Show the draft and get the person's approval (`reference/interview.md`, "The draft of each file").
6. Write the file and mark it `[x]`.

## Check

Before the final screen, check the profile as `modes/check.md` says (the script, or by reading), and fix each
problem with the person.

## Screen N9: done

- Breadcrumb: **New › done**
- Tree: the full tree, every file `[x]`.
- Overview:
  - "Your profile is ready."
  - "To use it in any tool, start a chat with: Read `<profile>/README.md` first and follow it."
  - "If a tool reads a global instruction file (for example `~/.claude/CLAUDE.md` for Claude Code, a global
    `AGENTS.md` for Codex or `GEMINI.md` for Gemini CLI), add that line to it."
  - "Skills can find your profile by themselves if you set the environment variable `AI_PROFILE` to the profile
    folder. Set it yourself, or ask me for the command for your system."
  - "To see or change a part later, run `/papc` again and pick 'See or update my profile'."
- No question. Do not edit the global files of a tool yourself.
