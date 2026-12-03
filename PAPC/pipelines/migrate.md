# Pipeline: migrate a profile to the latest format

Bring a profile that exists (an older PAPC profile, or one made by hand) to the format in
`reference/profile-format.md`. The meaning of every rule stays the same: migrate moves and splits rules, and it adds
no rule.

## Rules

- Do not change the wording or the level of a rule. The only text that can change is a path to a moved file and the
  words "this file" when the rule now points to another file.
- Do not add a rule, even a suggested one. A part that the new format has and the profile does not have stays "not
  set".
- Keep the files that PAPC does not know (the person's own modules). They need no migration.
- Keep the level format that each file uses (`reference/profile-format.md`, "Levels").
- Keep a copy of each file that is split, as `<file>.removed`, until the person deletes it. A file or folder that only
  moves, with no change in its text, needs no copy.

## Step 1: find what is old

Compare the profile with `reference/profile-format.md` and the module templates. Make a numbered list of changes,
for example:

| Old | New |
| --- | --- |
| One `language.md` with the rules for one language and the tone table | `language/<language>.md` (writing style, spelling, punctuation, citations) and `language/tone.md` (choice of language, tone, rules for all languages) |
| No "Based on:" line in a language file | A "Based on:" line, only when a rule already names the guide (for example ASD-STE100). Otherwise "my own rules". |
| `tools.md`, `SDK/` and `MCP/` in the profile root | `tools/local.md`, `tools/SDK/` and `tools/MCP/`, with the index `tools/README.md` (`reference/profile-format.md`, "The tools folder") |
| A path to a moved file in `README.md` or in another profile file | The new path |

Search all files in the profile, and the folders inside it, for each old path. Files outside the profile that point
to it (for example a project that reads `language.md`) are in the list too, marked "outside the profile".

## Step 2: sort the rules of a split file

For each rule in a file that is split, pick the new file by the "Owns:" line of each module template. Rules that
mention the tone, the context, the energy or another file's voice go to `tone.md`. Rules about the words, spelling,
punctuation and a style guide go to the language file. Keep each rule under its old level.

## Screen MG1: the migration plan

- Breadcrumb: **Update › Migrate**
- Tree: the full tree of the profile after the migration, with `[+]` on new files, `[-]` on files that become
  `.removed` copies and `[~]` on changed files. A new folder shows as one line.
- Overview: the numbered list of changes from step 1, and for each split file, where each of its rules goes (rule,
  level, new file).
- Question: "Do you want to migrate your profile?"
- Options:
  1. Yes, make all the changes (recommended)
  2. Only some changes: write their numbers
  3. Show me each new file first
  0. Back

## Step 3: write

Show each new file before you write it if the person picked 3. Then run `finish.md`, with these additions:

- Rename each split file to `<file>.removed`. Do not delete it. Move the files that only move.
- Change the paths in files outside the profile only for the changes that the person picked.
- After the checks, compare the rules: every rule of the old files is in exactly one new file, with the same level.
  Report the count of rules before and after.
