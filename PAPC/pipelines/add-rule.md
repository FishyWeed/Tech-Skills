# Pipeline: add a rule

Input: the rule in the person's words, if they gave it, and the module, if they named it (`modes/edit.md`).

1. If you do not have the rule yet, ask: "What should the rule say?" Then show it back as one clear instruction, and
   ask: 1. Use it (recommended)  2. Change it.
2. **Find the owner.** Read the "It owns" column of the table in `README.md`, and pick the file that owns the topic of
   the rule. Ask: "This rule fits `<file>`, because it owns <topic>."
   1. Put it in `<file>` (recommended)
   2. Put it in another file: show the other files as numbered options
   3. Make a new module for it (`add-module.md`)
   If the person named a module that does not own the topic, still suggest the owner first, and let them choose.
3. **Check for a duplicate.** Search all profile files for a rule with the same meaning. If you find one, show it and
   ask: 1. Change that rule instead (`change-rule.md`)  2. Add the new rule anyway  3. Cancel.
4. **Check for a conflict.** If the new rule conflicts with a rule in another file, show both and ask which one wins.
   Change the other rule or its level only if the person picks that.
5. **Ask for the level** with the five options from `change-level.md`, step 2. Mark the level that fits best
   "(recommended)": safety rules 5, firm habits 3, defaults 2, wishes 1.
6. Mark the file `[~]` in the tree, and add the rule under its level, in the format that the file already uses.
7. Run `finish.md`.
