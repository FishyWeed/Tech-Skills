# architecture: interview

`architecture.md` owns how code is structured. The way of working (tests, commits, choices) belongs to `work.md`. The
breadcrumb is **New › architecture · question <N> of 3**. The tree is the full tree, with `architecture.md` marked
`[>]`.

## Screen N-A1: the goal

Question: "What matters most to you in the structure of your code?"

1. I can always understand and change my code: it stays clean and easy to extend (recommended)
2. I can build fast: structure matters less than speed
3. The code is small and simple
4. Other: write your goal

## Screen N-A2: suggested rules

Show the suggested rules (`reference/interview.md`, "Suggested rules"):

1. [Level 4] Keep the structure clean after each change, so that the code is easy to extend and edit.
2. [Level 4] If a quick fix would damage the structure, make the clean fix or tell me first.
3. [Level 4] Keep one fixed place for each kind of thing: settings in config files, data in data files, secrets in one
   `.env` file.
4. [Level 4] Keep one copy of each thing. Do not duplicate a component, a value or a rule.
5. [Level 4] If a problem exists in a shared part or in similar parts, fix all of them, not only one.
6. [Level 3] Give each feature its own folder and each component its own file.
7. [Level 3] Make each component reusable. Pass project-specific data in as settings.
8. [Level 3] Reuse the design system and the existing components before you make new ones.
9. [Level 3] Make each part easy to remove. Delete what becomes redundant.
10. [Level 3] Keep a short guide in each project that tells where each new thing goes.
11. [Level 3] Write comments that say why, in plain words.
12. [Level 2] After a batch of features, clean up and refactor with no change in behavior. Then run the checks.
13. [Level 1] Prefer one complete framework with good built-in architecture over parts that you add yourself.

Answer line: "Answer `all`, the numbers you want, `none`, change a level (`4 -> 3`) or add your own rule with `+`."

## Screen N-A3: own rules

Question: "Is there another rule about the structure of your code?"

1. No, that is all (recommended)
2. Yes: write it

Show each own rule back as one clear instruction, and ask for its level.
