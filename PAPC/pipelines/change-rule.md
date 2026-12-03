# Pipeline: change the wording of a rule

Input: the module and the rules that the person picked (`modes/edit.md`).

1. Mark the file `[~]` in the tree.
2. For each picked rule, show it and ask: "How should it read?"
   1. Write the new wording myself
   2. Make it clearer, with the same meaning (you suggest a wording)
   3. Keep it as it is
3. Show the new wording back as one clear instruction, and ask: 1. Use it (recommended)  2. Change it again.
4. If the new wording changes the topic so that another module owns it, say so, and offer: 1. Move it to that module
   (recommended): run `remove-rule.md`, then `add-rule.md`  2. Keep it here.
5. Keep the level of the rule. To change the level too, run `change-level.md` after this pipeline.
6. Run `finish.md`.
