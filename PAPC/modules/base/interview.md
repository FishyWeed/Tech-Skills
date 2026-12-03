# base: interview

`base` writes `AGENTS.md` and `README.md`. It has no questions: build both files from the choices of the person.

1. Write `AGENTS.md` from `AGENTS.template.md`, with no change. If the profile language is not English, translate the
   sentence and keep `README.md` as it is.
2. Fill `README.template.md`:
   - `<READ-ALWAYS>`: the chosen files whose template says `Read: always`, in the order of the tree, joined as a list
     with "and" before the last one and no comma before "and".
   - `<READ-WHEN>`: one line for each chosen file whose template gives a condition in `Read:`, as "Read `<file>` only
     when <condition>." For `tech/`, add: "Do not read it by default." Leave the part out if there is none.
   - `<ROWS>`: one row for each chosen file. Take "It owns" from the `Owns:` line of the module's `template.md`. For a
     language file, write the language name instead of "one language" (for example "The rules for writing in English:
     ..."). Take the levels from the level headings that the written file has.
3. If the profile has `tools/local.md`, `tools/SDK/` or `tools/MCP/`, also write `tools/README.md` from
   `modules/tools/index.template.md`, with a row for each part that exists. Give `README.md` one read line for it:
   "Read `tools/README.md` only when a task runs commands or can use my tools, an SDK or an MCP server."
4. Show the drafts and get the person's approval, as for every module.
