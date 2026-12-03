# Pipeline: change the level of a rule

Input: the module and the rules that the person picked (`modes/edit.md`).

1. Mark the file `[~]` in the tree.
2. For each picked rule, show it with its current level, and ask: "Which level?"
   1. Level 5 ABSOLUTE: never break it
   2. Level 4 MANDATORY: only my direct instruction overrides it
   3. Level 3 REQUIRED: apply it, and tell me when you cannot
   4. Level 2 DEFAULT: apply it unless the task needs something else
   5. Level 1 PREFERENCE: apply it when it costs nothing

   Mark the current level "(now)".
3. If the person lowers a Level 5 or Level 4 rule, say in one full sentence what changes: a model may then break it
   for a stronger reason. Ask: 1. Lower it  2. Keep the current level.
4. Move the rule to the new level in the file. Use the format that the file already uses: a `## Level <N>: <NAME>`
   heading, or a `Level <N>:` mark at the start of the bullet.
   - If the file has no heading for the new level, add it in the right place (highest level first).
   - If the old heading has no rules left, remove it.
   - If the old level starts with a scope line (for example "Apply this to everything you write: ..."), the moved rule
     loses it. Ask: 1. Add the same scope line to the new level (recommended)  2. No scope line there.
5. Run `finish.md`. It updates the levels column in `README.md`.
