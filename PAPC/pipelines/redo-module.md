# Pipeline: go through a module again

Input: the module, and the part of it if the person named one (for example "spelling" or "the tone table")
(`modes/edit.md`).

1. Mark the file `[~]` in the tree.
2. Read `modules/<module>/interview.md` and the current file.
3. If the person named one part, show only the screens of that part. Otherwise show all screens of the module.
4. In each screen, mark the current answer "(now)" instead of "(recommended)". If the current rule matches no option
   (for example a rule that the person wrote in their own words), add it as the first option, "Keep my current rule:
   <the rule>", marked "(now)". In a list of suggested rules, mark the rules that the file already has "(now)". The
   person can keep everything with `keep`.
5. **One part:** change only the rules of that part, in place, in the current file. Keep every other line of the file
   as it is: its other rules, its order, its format and its level headings.
6. **The whole module:**
   1. Keep the rules that the person added in their own words (rules that are not in `interview.md`). Show them as a
      numbered list at the end, and ask which to keep: `all` (recommended), numbers or `none`.
   2. If PAPC made the file, build the new file from `modules/<module>/template.md` and the answers.
   3. If the person made the file by hand, ask: 1. Change the rules in place, and keep my file's structure
      (recommended)  2. Rebuild the file from the PAPC template.
7. Run `finish.md`.
