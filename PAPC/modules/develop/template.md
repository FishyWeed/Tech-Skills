<!-- Owns: The order of work in a software project, and the list of SDK files. Read: only when I start or build a
software project. This file holds only the order (levels "-"); the SDK files in tools/SDK/ hold rules with levels. Leave out
a step line that names a tool or a file that the profile does not have. Leave this comment out of the written file. -->
# Develop a project

Read this file only when I ask you to follow it, or when I start or build a software project. It gives the order of
the work, from the start of a project to the commit. In this file, paths are relative to this folder.

This file holds only the order. The rules for each step are in the files that own them. Do not copy them here.

## 0. Before you start

1. Read `README.md` and the files in its read steps, if you did not read them in this session.
2. Read the project's guide and its instruction files: `CLAUDE.md`, `AGENTS.md` or `GEMINI.md`.
3. <MEMORY: from screen N-D2, for example "Load the project's context memory with CTX-PLINE, if it has one. If it has
   none, ask me if you can add it.">
4. Run `git status`. If there are changes that you did not make, tell me before you continue.

## 1. Plan

1. State the goal, what is in scope and what you leave out.
2. For a new project, choose the stack, as `architecture.md` says.
3. If the project has a user interface, read the SDK files in "SDKs" below, and suggest the ones that fit.
4. Tell me how the design scales, how it runs in production and how secure it is.
5. Ask me about the big choices. Decide the small choices and tell me what you chose.

## 2. Set up (new projects only)

1. Make the structure that `architecture.md` asks for, with one `.env` file for secrets and a project guide.
2. Add `.env` to `.gitignore` before the first commit.
3. Add the checks that the stack gives: a linter, a formatter, a type check and a test runner.

## 3. Build

1. Make one complete change at a time. Keep the structure clean after each change (`architecture.md`).
2. Reuse the design system and the existing components before you make new ones.
3. Make interfaces fit the devices in `preferences.md`.
4. Keep progress in files, so that another session can continue.

## 4. Test

1. Run the tests and the checks.
2. Open or render each changed screen and look at it.
3. Report what you could not verify.

## 5. Clean up

<CLEANUP: from screen N-D2, for example "After a batch of features, run TidyLint (`/tidylint` in Claude Code). Then run
the tests again." If the person has no cleanup tool: "After a batch of features, refactor with no change in behavior,
then run the tests again.">

## 6. Document

1. Update the project guide if the structure changed.
2. <DOCS: from screen N-D2, for example "If I need assignment documents for the project, use DocPC (`/docpc` in Claude
   Code).">

## 7. Finish

1. Commit and push only when I ask.<COMMIT-EMAIL: if about-me.md has a commit email: " Use the commit email in
   `about-me.md` for public repositories.">
2. <SAVE: from screen N-D2, for example "Save the session context (CTX-PLINE).">

## SDKs

Each SDK has its own file in `tools/SDK/`, in a folder that names what it does. Read a file only when its condition fits
the project.

| File | SDK | Read it when |
|---|---|---|
<SDK-ROWS: one row for each SDK from screen N-D3.>

To add an SDK, put its file in the `tools/SDK/` folder for what it does. If no folder fits, make one. Then add a row to
this table.
