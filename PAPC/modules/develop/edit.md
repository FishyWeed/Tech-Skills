# develop: edit

## Screen DV1: develop

- Breadcrumb: **Update › develop**
- Tree: the full tree, with `develop.md` marked `[?]`.
- Overview: "What is built in develop:", then:
  - Tools in the steps: <the tools that the steps name, or "none">
  - SDKs: <the SDK files, or "none">
- Question: "What do you want to change?"
- Options, each with "(now: <current choice>)":
  1. The tools in the steps (N-D2)
  2. Add an SDK (N-D3)
  3. See or change an SDK file: show the SDK files as options. Show only `tools/SDK/` in the tree. Then show the file's
     sections ("When to use it", "How to use it") and the common options of a module screen for that file.
  4. Remove an SDK: show the SDK files as options, then `pipelines/remove-module.md` for that file

  Then the common options of a module screen (`modes/edit.md`).

## Rules for changes

- `develop.md` holds only the order of the work. A rule for one step belongs to the file that owns its topic.
- When an SDK file is added or removed, change the "SDKs" table in `develop.md` and the table in `README.md`.
- When an SDK file changes, ask whether to check the current version on npm and update its "Checked on" line.
