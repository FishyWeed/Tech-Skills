# Profile checks

Run these checks after the `new` mode and after every change in the `edit` mode. Fix each problem with the person.

1. Every file in the table of `README.md` exists, and every file in the profile root and in its module folders has a
   row (except `AGENTS.md`, `README.md` and `*.removed` copies).
2. The levels column of each row matches the levels in that file, highest first. A file can mark levels with
   `## Level <N>: <NAME>` headings or with `Level <N>:` at the start of a bullet. Both count. For a folder row, compare the levels of all
   files in the folder, except when the row shows `-`: such a folder (for example `tech/`, with projects that have
   rules of their own) is not checked for levels.
3. The levels in a file with headings go from the highest to the lowest.
4. No rule appears in two files.
5. No file holds a password, a key, a token or a government ID number.
6. Every file that `README.md` names exists.
