# Mode: import

Build a profile, or add to one, from rules that the person already has: instruction files of AI tools and custom
instructions. Every screen follows `reference/interview.md` and starts with the tree (`reference/tree.md`).

## Rules

- Import only rules that the person wrote or chose. Ask about each source: "Did you write these rules, or choose them
  yourself?" A file that a model or another person wrote is not the person's own rule until the person accepts each
  rule from it.
- Do not change the source files. Only read them.
- Keep the wording of each rule, unless the person asks for a clearer wording. Then show both.
- Do not import a password, a key, a token or a personal detail into a rule file. Personal details go to `about-me.md`,
  after the person picks them.

## Screen I1: sources

- Breadcrumb: **Import · question 1 of 2**
- Tree: the tree of the profile, if one exists; if not, the tree of a new profile with the recommended files `[ ]`.
- Question: "Where are the rules that you already have? Pick all that apply."
- Options:
  1. A file in a project: `CLAUDE.md`, `AGENTS.md` or `GEMINI.md`
  2. A rules file of an editor, for example `.cursorrules` or the files in `.cursor/rules/`
  3. A global instruction file of a tool, for example `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` or
     `~/.gemini/GEMINI.md`
  4. Custom instructions from a chat app: I will paste them
  5. Other: write the path or paste the text
  0. Back

For 1, 2, 3 and 5, ask for the paths. Read each file. If a file imports other files (for example a line that starts with
`@`), ask before you read them too.

## Step: sort the rules

1. Split each source into single rules: one instruction each. A description of a tool or a command that the person
   uses in many projects becomes a row for `tools/local.md`. Leave out other text that is not a rule (for example a project
   description or the commands of one project).
2. For each rule, find the module that owns its topic (the `Owns:` line of each `modules/<module>/template.md`), and
   suggest a level: Level 5 for "never" safety rules, Level 4 for "always" or "mandatory", Level 3 for firm habits and
   Level 2 for the rest.
3. Leave out a rule that the profile already has. Mark a rule that conflicts with a rule of the profile.

## Screen I2: the rules found

- Breadcrumb: **Import · question 2 of 2**
- Tree: the full tree, with the files that would get rules marked `[+]` (new) or `[~]` (changed).
- Overview: the rules as a numbered list, grouped by file: "[Level <N>] <rule> (from <source>)". A conflict has
  "(conflicts with <file>: <rule>)" after it.
- Question: "Which rules do you want in your profile?"
- Answer line: "Answer `all`, the numbers you want, `none`, change a level (`3 -> 4`) or move a rule (`5 -> work.md`)."

## Step: write

1. For a file that does not exist yet, build it from `modules/<module>/template.md` with the picked rules. Do not ask
   the interview screens of the module, but offer them at the end: "Do you want to go through `<module>` for the parts
   that the import did not cover?" 1. Yes  2. No (recommended).
2. For a file that exists, add the rules with `pipelines/add-rule.md`, steps 3 to 6, without the questions that the
   import already answered.
3. If there is no profile yet, also write `meter.md` and the `base` files, as `modes/new.md` says.
4. Run `pipelines/finish.md`.
5. Tell the person that the old source files still hold the same rules. Offer `modes/connect.md`, so that each tool
   reads the profile instead.
