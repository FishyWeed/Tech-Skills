# base: edit

## Screen BS1: README.md

- Breadcrumb: **Update › README.md**
- Tree: the full tree, with `README.md` marked `[?]`.
- Overview: "What is built in README.md:", then:
  - Read in every session: <the files in read step 2>
  - Read only when needed: <each file with its condition, or "none">
  - Change rules: <the number of rules>
- Question: "What do you want to change?"
- Options:
  1. When a file is read: move it between "every session" and "only when needed", or change its condition
  2. What a file owns: the "It owns" text of one row
  3. The change rules (screen R1 for the "When I ask you to change these rules" part)
  0. Back

`AGENTS.md` is not in the list of screen E2. It has one fixed sentence, which changes only in a translation.

## Rules for changes

- Do not edit the table or the read steps by hand in other pipelines. `pipelines/finish.md` updates them from the
  files.
- When a file moves out of read step 2, ask for its condition: "Read `<file>` only when ...".
- Keep the "It owns" text short, and make it match the file.
