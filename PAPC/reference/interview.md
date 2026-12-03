# How to run the interview

PAPC runs as a fixed set of **screens**. The mode files, the module files and the pipelines define each screen. Every
model must show the same screens in the same order, so that the session is the same in every tool.

## Rules for screens

- Show the screen text word for word. Fill only the parts in angle brackets (`<...>`).
- Do not add, remove or reorder options. Do not add text between the parts of a screen.
- Show one screen in each message, and wait for the answer.
- If the answer does not match an option, show the same screen again with one line on top: "Please answer with a
  number from the list, or with your own words for 'Other'."

## The parts of a screen

Every screen has these parts, in this order:

1. **The breadcrumb**: the path of screens to this one, in bold, for example **Update › language › English**. In the
   `new` mode, add the step, for example **New › language › English · question 2 of 5**. Count only the screens that
   you show: when a screen is skipped (for example the spelling screen for a language other than English), the
   total goes down.
2. **The tree**, as `tree.md` says. The screen says which tree to show.
3. **The overview**, only on screens that define one: what is built in this part, one line per item.
4. **The question**, in one or two short sentences.
5. **The options**, as a numbered list.
6. **The answer line**, for example "Answer with a number, several numbers (`1,3`) or your own words."

## Options

- Number the options from 1. Keep each option short: one line.
- Mark the suggested option with "(recommended)". In the `edit` mode, mark the current choice with "(now)".
- Where a screen allows it, the last options are "Other: write your own answer" and "Skip this question".
- Every screen after the first has the option `0. Back` as the last line. It shows the screen before.
- If the person may pick more than one option, say so in the answer line.
- If the person answers in their own words, turn the answer into a rule and show it back before you use it.

## Suggested rules

Some screens offer a list of suggested rules. Show them as a numbered list, each with its suggested level:

```
1. [Level 5] Do not enter or store my passwords. I sign in myself.
2. [Level 5] Do not claim a test or a check that you did not run.
```

The person can answer:

| Answer | Meaning |
| --- | --- |
| `all` | Accept all rules with their suggested levels. |
| `1,3,4` | Accept only these rules. |
| `none` | Accept no rules from the list. |
| `keep` | Keep the rules as they are now (`edit` mode). |
| `2 -> 4` | Accept rule 2 at Level 4 instead of its suggested level. |
| `2: <new text>` | Accept rule 2 with the person's own wording. |
| `+ <text>` | Add a rule of their own. Ask for its level if they did not give one. |

The person can combine answers, for example `1,3,4 2->3 + Reply in short paragraphs`.

## The draft of each file

When the questions of a module are done:

1. Show the draft of the file in a code block, as it will be on disk.
2. Ask: "1. Write it (recommended)  2. Change something  3. Start this module again  4. Leave this module out".
3. Write the file only after the person picks 1. Then mark it `[x]` in the tree.

## Language of the interview

Ask the questions in the language that the person writes to you. The language of the profile files is a separate
choice (`modes/new.md`).
