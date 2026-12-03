# Pipeline: remove a module

Input: the module (`modes/edit.md`).

1. `AGENTS.md`, `README.md` and `meter.md` cannot be removed: every profile needs them. If the person picks one, say
   why, and stop this pipeline.
2. Mark the file `[-]` in the tree.
3. Show the file and say in full sentences: "This deletes `<file>` and its <N> rules. No model will follow them after
   this." Ask:
   1. Delete it
   2. Keep a copy: rename it to `<file>.removed` (recommended), so that no model reads it, and you can bring it back
   3. Cancel
4. Delete or rename the file only after the person picks 1 or 2.
5. Run `finish.md`. It removes the file from the read steps and the table in `README.md`.
