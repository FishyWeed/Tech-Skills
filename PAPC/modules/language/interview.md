# language: interview

The `language` module makes the folder `language/` with one file for each language that the person writes in, for
example `language/english.md`. Each file owns how text reads in that language: the style or guide, spelling,
punctuation and citations. The tone in each context is the same for all languages, so `language/tone.md` owns it
(module `tone`). How a reply is organized belongs to `replies.md`.

While you build this folder, show only `language/` in the tree (`reference/tree.md`, "The folder tree").

The suggested level for the rules is Level 3, and Level 2 for the rules marked so. The person can change any level.

## Screen N-L0: which languages

- Breadcrumb: **New › language**
- Tree: `language/` only, with `tone.md` marked `[ ]`. Add each language file as `[ ]` after the answer.
- Question: "Which languages do you write in with AI? Each language gets its own file."
- Options:
  1. English (recommended)
  2. Malay
  3. Chinese
  4. Spanish
  5. Other: write the languages
- Answer line: "Answer with one or more numbers (`1,3`) or your own words."

Make one file for each language, in the order of the answer. Ask screens N-L1 to N-L5 for each language, one language
at a time. The breadcrumb names the language, for example **New › language › English · question 1 of 5**.

## Screen N-L1: writing style or guide

Question: "Which writing style or guide should the AI follow in <LANGUAGE>?"

For English:

1. Plain English: short sentences, the active voice and common words (recommended)
2. ASD-STE100 Simplified Technical English: a strict standard from the aerospace industry; one meaning for each
   word, at most 20 words in an instruction
3. A published style guide: then ask which one
4. No fixed style: write naturally
5. Other: describe the style

For other languages:

1. Clear and simple: short sentences and common words (recommended)
2. Formal: complete sentences and formal words
3. A published style guide: write its name
4. No fixed style: write naturally
5. Other: describe the style

For "Plain English" or "Clear and simple", write rules such as "Write short sentences, with at most 25 words." and
"Use the active voice." For ASD-STE100, write its rules as a short list (one meaning per word, at most 20 words in an
instruction and 25 in a description, the active voice, no phrasal verbs, no slang or idioms, keep "the", "a" and
"an"). For "No fixed style", write no style rule.

For a published English guide, ask: "Which guide?"

1. Microsoft Writing Style Guide: friendly, clear text for software and technology
2. Google developer documentation style guide: technical documents for developers
3. The Chicago Manual of Style: books, articles and formal publishing
4. AP Stylebook: news and journalism
5. Other: write the name of the guide

Write one rule that names the guide, for example "Follow the Microsoft Writing Style Guide." Write the person's own
changes to the guide as separate rules.

## Screen N-L2: spelling (English only)

Question: "Which spelling do you use?"

1. American ("color", "organize")
2. British ("colour", "organise")
3. British with -ize ("colour", "organize")
4. Either is fine
5. Other: describe it

## Screen N-L3: the Oxford comma (English only)

Question: "Do you use a comma before 'and' in a list (the Oxford comma)?"

1. Yes: "red, white, and blue"
2. No: "red, white and blue"
3. No preference

## Screen N-L4: suggested style rules

Question: "Which of these rules do you want in <LANGUAGE>?" Show the suggested rules (`reference/interview.md`):

1. [Level 3] Keep code, commands, paths, names and error text exactly as they are.
2. [Level 3] Keep a term the same everywhere. Do not alternate two words for one thing.
3. [Level 3] Do not use emoji in technical text.
4. [Level 2] Do not use stock phrases such as "Great question" or "I hope this helps".
5. [Level 2] Explain a technical term in a few plain words the first time you use it.

Answer line: "Answer `all`, the numbers you want, `none`, or add your own rule with `+`."

If a rule would be the same in two language files (for example "Write short sentences, with at most 25 words."), keep
it only once: in `language/tone.md`, at its level, as "For all languages: <the rule>". Remove it from the language
files, and tell the person.

## Screen N-L5: citation style

Question: "Do you write academic text in <LANGUAGE>? If yes, which citation style do you use?"

1. I do not write academic text in this language (recommended if unsure)
2. APA (7th edition)
3. Harvard
4. IEEE
5. MLA
6. Chicago
7. It changes with each assignment: ask me
8. Other: write the style

For 2 to 6, write one rule, for example "In academic text, cite sources in APA 7 style." For 7, write "In academic
text, ask me which citation style to use." For 1, write nothing.
