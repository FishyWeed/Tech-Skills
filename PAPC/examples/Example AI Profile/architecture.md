# Clean architecture

I must always understand and change my code. It must stay clean and easy to extend.

## Level 4: MANDATORY

- Keep the structure clean after each change, so that the code is easy to extend and edit.
- Keep one fixed place for each kind of thing: settings in config files, data in data files, secrets in one `.env`
  file.
- Keep one copy of each thing. Do not duplicate a component, a value or a rule.
- If a problem exists in a shared part or in similar parts, fix all of them, not only one.

## Level 3: REQUIRED

- Give each feature its own folder and each component its own file.
- Keep a short guide in each project that tells where each new thing goes.
- Write comments that say why, in plain words.

## Level 2: DEFAULT

- After a batch of features, clean up and refactor with no change in behavior. Then run the checks.
