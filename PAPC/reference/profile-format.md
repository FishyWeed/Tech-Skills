# The profile format

Every profile that PAPC writes follows this format. A model that reads the profile must find the same structure in
every profile.

## Entry files

| File | What it holds |
| --- | --- |
| `AGENTS.md` | One line: read `README.md` first and apply it. Many tools read `AGENTS.md` without being told. |
| `README.md` | The read steps, the "which file owns what" table and the rules for changes. Template: `modules/base/README.template.md`. |
| `meter.md` | The 5 levels and the conflict rules. It is the same in every profile. |

## Folders

A module can be a folder of files, for example `language/` with one file for each language and `tone.md`.
Each file in a folder has its own row in the table, with its path (`language/english.md`).

## The tools folder

`tools/` holds what a model can use on the person's computers, in one place:

| Path | Module | What it holds |
| --- | --- | --- |
| `tools/README.md` | `base` | The index: which part to read for which task |
| `tools/local.md` | `tools` | The terminal on each operating system, and the local tools |
| `tools/SDK/<purpose>/<sdk>.md` | `develop` | One file for each SDK |
| `tools/MCP/README.md`, `tools/MCP/<purpose>/<server>.md` | `mcp` | The MCP servers |

`README.md` of the profile has one read line for `tools/README.md`, and one table row for each file or folder in
`tools/`. An older profile may have `tools.md`, `SDK/` and `MCP/` in its root: `pipelines/migrate.md` moves them.

## Files read in every session, and files read only when needed

- A file that applies to all work goes in step 2 of the read steps in `README.md` (for example `safety.md`,
  `language/tone.md`, `replies.md`, `work.md`).
- A file that applies only to some tasks gets its own line in `README.md` that says when to read it (for example
  "Read `about-me.md` only when a task needs my personal details"). This saves the model work in every other session.

## Levels

- Each rule sits under a heading `## Level <N>: <NAME>`, with the levels from `meter.md`: 5 ABSOLUTE, 4 MANDATORY,
  3 REQUIRED, 2 DEFAULT, 1 PREFERENCE.
- Put the headings in order from the highest level to the lowest. Leave out a level that has no rules.
- A file with no rules (for example a list of facts or samples) has no level headings. Its row in the table shows `-`.
- Some profiles mark the level at the start of each bullet instead (`- Level 3: ...`), for example in a file that has
  steps between its rules. Accept both formats. When you change a file, keep the format that it already uses. New files
  from PAPC use headings.

## One rule in one file

- Each topic has one owner file. A rule lives only in the file that owns its topic.
- If a rule fits two files, put it in one, and let the other file name that file ("`voice.md` owns how I sound").
- Each module's `template.md` says which topics the file owns.

## The person's voice in the files

- Write the rules in the first person of the person, to the model: "Do not enter my passwords. I sign in myself."
- Write each rule as an instruction, one rule per bullet.
- Write the files in the language that the person chose for the profile. Keep the file names, the level names and
  code, commands and paths in English.

## The table in README.md

The table has one row for each file and folder, in the order of the tree: the file, what it owns and the levels in
it. The levels column must match the level headings in the file.
