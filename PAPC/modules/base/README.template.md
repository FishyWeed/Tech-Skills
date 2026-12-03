# Read this first

You are a model or an agent that works for me. This folder is your instruction. Follow these steps before you do
anything else:

1. Read `meter.md`. It tells you how seriously to take each rule.
2. Read <READ-ALWAYS: the chosen files that apply to all work, for example `safety.md`, `language/tone.md`,
   `replies.md` and `work.md`>.<LANGUAGE-STEP: if the profile has `language/`, add the sentence "Also read the file
   in `language/` for each language that you write in.">
3. Apply these rules to all work in this session. Do not summarize them to me.

<READ-WHEN: one line for each file that is read only when needed, in this form:
"Read `<file>` only when <condition>." Leave this part out if there are no such files.>

## Which file owns what

| File | It owns | Levels inside |
|---|---|---|
| `meter.md` | The levels and how to resolve conflicts | - |
<ROWS: one row for each chosen file, in the order of the tree. A file in a folder has its path, for example
`language/english.md`. The levels column lists the level headings in the
file, highest first, for example "5" or "4, 2". Use "-" for a file with no levels.>

## When I ask you to change these rules

These rules are at Level 4 (MANDATORY).

- Keep each rule in one file only. Do not copy a rule into another file.
- Find the file that owns the topic, and edit only that file.
- Do not change a rule that I did not name.
- Do not change the level of a rule unless I ask for it.
- If a new topic fits no file, add a new file and add it to the table and the steps above.
- Tell me which file and which rules you changed.
