# Add a project or a skill

Read this file only when I ask you to add a project or a skill to `tech/`.

## Every project

1. Make a new folder in `tech/`. Name the folder after the topic.
2. Add a `README.md` to the new folder. State the goal, the status and what exists.
3. Add a row for the folder to the project table in `tech/README.md`.
4. Keep project details in the project folder only.

## A skill (a project that an AI model runs)

Do the steps above, then these:

1. Give it a `SKILL.md` for the model (with a frontmatter `name` in lowercase and a `description`), an `AGENTS.md` that
   points other agents to `SKILL.md`, a `README.md` for people and a `SETUP.md` with the install steps.
2. Copy the section "Your AI profile" below into `SKILL.md`, after the rules. Fill in the profile files that the skill
   needs for its job.
3. Keep private data (paths, names, details) in a `local/` folder, and keep it out of git.
4. Install it for my tools only after I say yes.

## The profile hook (copy into each skill)

```markdown
## Your AI profile

Some users keep an **AI profile**: a folder of their own rules for AI tools, with a `README.md` that has a "Which file
owns what" table (for example a profile made with PAPC). If the user has one, follow it, so that the work fits the
user.

1. **Find the profile.** Use the folder in the environment variable `AI_PROFILE`. If it is not set, use the profile path
   in this skill's `local/setup.md`, if it has one. If neither exists, ask the user once: "Do you have an AI profile
   folder? If yes, where is it?" If the user has none, skip this section.
2. **Read** the profile's `README.md`, then only the files that this skill needs: <FILES: the topics and example file
   names>. Use the table in `README.md` to find them, because the file names can differ.
3. **Which rules win.** The profile's Level 5 and Level 4 rules win over this skill. At Level 3 and lower, this skill's
   rules win for its own job. If a profile rule stops a step of this skill, tell the user.
4. **Keep the profile private.** Do not copy profile content into this skill folder, the project or a commit, and do not
   send it to an external service.
```
