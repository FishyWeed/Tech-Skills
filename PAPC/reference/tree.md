# The profile tree

Show the profile tree at the top of every interview message, so that the person always sees what exists, what you
build now and what comes next.

## Markers

| Marker | Meaning |
| --- | --- |
| `[x]` | Written to disk |
| `[>]` | You build it now |
| `[ ]` | Planned: the person chose it, and it is not written yet |
| `[?]` | You show it now and change nothing (`edit` mode, an overview screen) |
| `[~]` | You change it now (`edit` mode) |
| `[+]` | You add it now (`edit` mode) |
| `[-]` | You remove it now (`edit` mode) |

Use these plain-text markers only. Some tools do not show emoji or special symbols correctly.

## The full tree

Show the full tree when you build a file in the profile root, and in the summary messages of the `new` mode.

- Draw it in a code block, with `├──`, `└──` and `│`.
- Put the profile folder name on the first line, with a `/` at the end.
- List the files in the order of the profile's read steps: `AGENTS.md`, `README.md`, `meter.md`, the files read in every
  session, the files read only when needed, then the folders.
- Put a short comment after the marker: what the file owns, in 3 to 6 words.
- Show only the files that the person chose. Do not show modules that the person did not pick.

Example, while you build `replies.md`:

```
My AI Profile/
├── AGENTS.md         [ ]  pointer to README.md
├── README.md         [ ]  read steps, file table
├── meter.md          [x]  the 5 levels
├── safety.md         [x]  absolute safety rules
├── language/         [x]  writing in each language, tone
├── replies.md        [>]  reply format
└── work.md           [ ]  how to do the work
```

In the full tree, a folder is one line. Its files show only in the folder tree.

`AGENTS.md` and `README.md` are written last, because the file table must match the files that exist.

## The folder tree

When you build or update a folder (for example `language/`), show only that folder, not the whole profile:

- Put the folder path on the first line, with its place in the profile in brackets.
- Show the files and subfolders of that folder only, with the same markers.
- When the folder is finished, show the full tree again in the next message.

Example, while you build `language/english.md`:

```
language/  (in My AI Profile/)
├── english.md        [>]  writing in English
├── malay.md          [ ]  writing in Malay
└── tone.md           [ ]  tone for each context
```

Example, while the person looks at English in the `edit` mode (**Update › language › English**):

```
language/  (in My AI Profile/)
├── english.md        [?]  writing in English
├── malay.md          [x]  writing in Malay
└── tone.md           [x]  tone for each context
```
