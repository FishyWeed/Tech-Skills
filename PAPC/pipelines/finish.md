# Pipeline: finish a change

Every pipeline of the `edit` mode ends here.

1. **Show the change before you write it.** For each changed file, show the lines before and after:

   ```
   work.md, Level 2 -> Level 3
   - before: [Level 2] Keep progress in files, so that another session can continue.
   + after:  [Level 3] Keep progress in files, so that another session can continue.
   ```

   Ask: 1. Write it (recommended)  2. Change something  3. Cancel this change.
2. **Write the files** only after the person picks 1.
3. **Update `README.md`**, if the change needs it:
   - The levels column of each changed file, from the levels that the file now has.
   - A row and a read-step entry for an added file; remove them for a removed file.
   - `tools/README.md`: a row for each part of `tools/` that exists (`modules/tools/index.template.md`).
   - Change nothing else in `README.md`.
4. **Check the profile** as `modes/check.md` says (the script, or by reading), and fix each problem with the person.
5. **Show the full tree.** Mark the changed files `[x]` again, and remove a deleted file from the tree.
6. **Report** in two or three lines: which files changed and which rules changed.
