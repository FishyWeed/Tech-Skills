# Mode: discover

Find new facts and habits about the person in their own notes and chats, and add the ones that they pick. Every screen
follows `reference/interview.md` and starts with the tree (`reference/tree.md`).

## Rules

- Do not change the sources. Only read them.
- Use only the person's own words and actions as evidence. A model's reply, a system message, a tool output and a text
  that AI wrote for the person are not evidence of their habits.
- A new habit needs one of these: the person states it, or the person does or asks for the same thing in two or more
  places. If it occurs only once, mark it "seen once".
- Personal details go to `about-me.md` only. Do not add passwords, keys, tokens, national ID numbers or other people's
  private details.
- Change no profile file before the person picks the items on screen D2.

## Screen D1: sources

- Breadcrumb: **Discover · question 1 of 2**
- Tree: the full tree, every file `[x]`.
- Question: "Where should I look? Pick all that apply."
- Options:
  1. Projects that I name: write the folders
  2. The project folders in a parent folder: write the parent folder, and I will show the list
  3. Notes or chats that I paste
  4. Other: write the source
  0. Back

In each project, read in this order, and stop early when a source has nothing new:

1. The project's context memory (for example `.claude/context/`, `.ctx/`, `.context/` or `.agents/context/`): the
   summary first, then the session files.
2. The project's instruction files: `CLAUDE.md`, `AGENTS.md` and `GEMINI.md`.
3. The memory notes of the tool, if you can read them.
4. The conversation logs of the tool, if you can read them. Read only the person's messages. If a log is large, search
   it. Do not read all of it.

## Screen D2: what I found

- Breadcrumb: **Discover · question 2 of 2**
- Tree: the full tree, with the files that would change marked `[~]`.
- Overview: a numbered list of what the profile does not have yet. For each item:
  - the habit, rule or fact in one sentence;
  - the file that owns the topic, and a suggested level;
  - the evidence: the source and the person's words, in a short quote;
  - "new", "changes <the rule now>" or "conflicts with <the rule now>";
  - "seen once", if it occurred only one time.
- Question: "Which items do you want in your profile?"
- Answer line: "Answer `all`, the numbers you want, `none`, change a level (`3 -> 4`) or change an item
  (`2: <new text>`)."

## Step: write

1. Write the picked items with `pipelines/add-rule.md` (steps 3 to 6) or `pipelines/change-rule.md`, with no questions
   that this screen already answered.
2. If `about-me.md` changed, change its "checked on" date to today.
3. Run `pipelines/finish.md`.
4. If you cannot write files, show the picked items as one block. For each item, give the file, the level and the exact
   text. Start the block with "I picked these items. Add them to my profile with PAPC." The person pastes the block
   into a chat that can write files.
