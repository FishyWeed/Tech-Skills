# Mode: check

Check a profile against the format, and help the person fix each problem. This mode only reads, until the person
picks a fix. The `new` mode, `pipelines/finish.md` and `pipelines/migrate.md` use the same check.

## How to check

1. Find the profile as `modes/start.md` says.
2. If you can run commands, run `python <skill>/checks/check.py "<profile>"`. It needs Python 3 and no packages. It
   prints one line for each problem, as `check <N>: <message>`, where `<N>` is the number of the check in
   `reference/checks.md`.
3. If you cannot run commands, do the six checks of `reference/checks.md` by reading the files.

## Screen C1: check results

- Breadcrumb: **Check**
- Tree: the full tree, every file `[x]`. Mark each file with a problem `[~]`.
- Overview: "No problems." or the problems as a numbered list, each with its check number and the file.
- Question: "What do you want to do?" (Leave out the question and the options if there are no problems.)
- Options:
  1. Fix the problems one at a time (recommended)
  2. Fix one problem: write its number
  3. Do nothing now
  0. Back

## Fixes

Run the pipeline for the kind of problem. Each fix ends with `pipelines/finish.md`, which runs the check again.

| Check | Problem | Fix |
| --- | --- | --- |
| 1 | A row with no file, or a file with no row | Ask: 1. Add the row (`finish.md`, step 3)  2. Remove the row  3. Rename the file to `<file>.removed` |
| 2 | The levels in the table do not match the file | Update the levels column from the file (`finish.md`, step 3) |
| 3 | The levels are not highest first | Move the level sections into order. Change no rule. |
| 4 | The same rule in two files | Show both, and ask which file keeps it (`pipelines/remove-rule.md` for the other one) |
| 5 | Something that looks like a password, a key or an ID number | Show the line, and ask the person to remove it. Do not copy the value into the chat. |
| 6 | `README.md` names a file that does not exist | Ask: 1. Fix the path  2. Remove the mention |
