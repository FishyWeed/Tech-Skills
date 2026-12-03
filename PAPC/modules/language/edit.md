# language: edit

The `language/` folder has one file for each language and the shared `tone.md`. While you show these screens, show
only `language/` in the tree.

If the profile has one `language.md` file instead of a folder (an older profile, or one not made by PAPC), treat it as
the file of its language, and go to screen L2. Keep the file where it is, and show the full tree with `language.md`
marked `[?]`. If the file also holds a tone table, add the option "Tone by context" to L2, before the common options:
it shows screen T1 for the same file.

## Screen L1: which language

- Breadcrumb: **Update › language**
- Tree: `language/` only, every file `[x]`.
- Question: "Which language do you want to see or update?"
- Options:
  - One option for each language file, as "<Language>", and "(default)" after the first one.
  - "Tone by context (all languages)": screen T1 in `modules/tone/edit.md`.
  - "Add a language": screens N-L1 to N-L5 of `interview.md` for the new language, then `pipelines/finish.md`.
  - "Remove a language": `pipelines/remove-module.md` for that file.
  - 0. Back

## Screen L2: one language

- Breadcrumb: **Update › language › <Language>**
- Tree: `language/` only, with this file marked `[?]`.
- Overview: "What is built in <Language>:", then one line for each item:
  - Based on: <the "Based on:" line, or "your own rules">
  - Writing style: <the style rules in a few words, or "not set">
  - Spelling: <the choice, or "not set"> (English only)
  - Oxford comma: <yes, no or "not set"> (English only)
  - Style rules: <the number of rules at each level, for example "4 at Level 3, 2 at Level 2">
  - Citation style: <the style, or "not set">
  - Applies to: <the scope line>
- Question: "What do you want to change?"
- Options: the parts, each with "(now: <current choice>)":
  1. Writing style or guide (N-L1)
  2. Spelling (N-L2, English only)
  3. Oxford comma (N-L3, English only)
  4. Style rules (N-L4)
  5. Citation style (N-L5)

  Then the common options of a module screen (`modes/edit.md`). For other languages, leave out 2 and 3 and number the
  options again.

## Rules for changes

- When the writing style, the guide or the citation style changes, update the "Based on:" line.
- When the spelling or the comma rule changes, check the examples in the file. They must follow the new rule.
- A rule about the tone in a context belongs to `tone.md`. A rule about the order or length of replies belongs to
  `replies.md`.
