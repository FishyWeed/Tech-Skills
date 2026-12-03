# tone: interview

The `tone` module makes `language/tone.md`. It owns the choice of language, the rules for all languages and the tone
in each context. Build it after the language files, in the same `language/` folder, and show only that folder in the
tree. The breadcrumb is **New › language › tone · question <N> of 4**.

## Screen N-T1: which language to use

Question: "Which language should the AI write in?"

1. The language that I write to it in (recommended)
2. Always <the first language from N-L0>
3. Other: write your rule

Write the answer as a Level 3 rule. Skip this screen if the person has only one language file, and write "Write in
<LANGUAGE>, unless I ask for another language." instead.

## Screen N-T2: contexts

Question: "What do you write with AI? Pick all that apply."

1. Replies to me in chat
2. Technical text: documents, code comments, commit messages
3. Formal text: applications, official letters
4. Academic text: assignments, reports, proposals
5. Emails to other people
6. Website content
7. Blog posts
8. LinkedIn or other professional posts
9. Casual messages and social posts
10. Other: write the context

## Screen N-T3: tone table

Build a table with one row for each context from N-T2. Start from these suggested values:

| Context | Friendliness | Formality | Energy | How it sounds |
|---|---|---|---|---|
| Replies to me | Neutral | Medium | Low | Plain and exact |
| Technical text | Neutral | Medium | Low | Plain and exact, no emoji |
| Formal text | Polite | High | Low | Complete sentences, no contractions or emoji |
| Academic text | Neutral | High | Low | Clear and objective; sources for claims |
| Emails to other people | Polite | Medium | Medium | Friendly and clear |
| Website content | High | Medium | Medium | Clear and confident, short text |
| Blog posts | High | Low | Medium to high | Friendly everyday language, like telling a story |
| LinkedIn posts | High | Medium | High | Friendly, everyday, with more energy |
| Casual messages | High | Low | Medium | Relaxed, like talking to a friend |

Show the table with the rows numbered. Question: "Is this how you want to sound? Change a row like
`3: friendliness high`."

1. Yes, use this table (recommended)
2. Change rows: write the changes

## Screen N-T4: unclear context

Question: "What should the AI do when it cannot tell what kind of text it writes?"

1. Ask me one question (recommended)
2. Use the tone of replies to me
3. Other: write your rule
