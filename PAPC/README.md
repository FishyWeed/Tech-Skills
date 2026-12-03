# PAPC: Personalized AI Profile Composer

PAPC is an AI skill that helps you build your own **AI profile**: a folder of plain Markdown rules that any AI model
or agent reads first. With it, every tool works the way you want: your safety rules, your language and tone, the shape
of replies and your way of working.

Status: beta. All modes and modules are built and tested by the maintainer (see "Modes" and "Modules").
To install it, follow [SETUP.md](SETUP.md).

## How it works

![How PAPC works](docs/workflow.drawio.svg)

The diagram is a draw.io file: open `docs/workflow.drawio.svg` in draw.io to edit it.

1. Start the skill (`/papc` in Claude Code, or tell any agent to read `SKILL.md` in this folder).
2. Pick from the menu: build a new profile, see and update the one you have, migrate or check it, import the rules
   that you already have, find new things about you, or connect your tools to the profile.
3. Answer the screens. Each screen has a breadcrumb (for example **Update › language › English**), the tree of your
   profile and numbered options. You answer with a number or your own words.
4. Review each change before PAPC writes it. PAPC writes only what you accept.
5. Point your tools to the profile: "Read `<your profile>/README.md` first and follow it."

The screens are fixed, so the session is the same in every tool. When PAPC works on a folder of your profile (for
example `language/`), the tree shows only that folder.

## What the profile looks like

```
My AI Profile/
├── AGENTS.md        pointer to README.md
├── README.md        read steps and the "which file owns what" table
├── meter.md         the 5 levels: how seriously to take each rule
├── safety.md        rules that a model must never break
├── language/
│   ├── english.md   how you write in English (one file for each language)
│   └── tone.md      which language to use, and your tone in each context
├── replies.md       how replies look
└── work.md          how to do the work
```

Each rule has a level from 5 (ABSOLUTE) to 1 (PREFERENCE), and each rule lives in one file only. So a later change
touches one file and nothing else.

## Modes

| Mode | Start | What it does |
| --- | --- | --- |
| Start | `/papc` | Shows the menu |
| New | `/papc new` | Builds a profile from zero, one screen at a time |
| Edit | `/papc edit`, or "change my spelling rule" | Shows what a part holds (what it is based on, the current choices, the rules by level) and changes one part: a rule's wording or level, a new or removed rule, one part of a module again, a new or removed module |
| Migrate | `/papc migrate` | Brings an older profile to the latest format. It moves and splits rules, and adds or changes none. |
| Check | `/papc check` | Checks the profile (every file in the table, the levels, no rule in two files, no secrets, no broken paths) and helps you fix each problem |
| Import | `/papc import` | Starts from the rules that you already have: `CLAUDE.md`, `AGENTS.md`, editor rules or custom instructions. You pick each rule. |
| Discover | `/papc discover` | Finds new habits and facts about you in your project notes and chats, with your own words as evidence. You pick what goes in. |
| Connect | `/papc connect` | Points your tools to the profile (Claude Code, Codex CLI, Gemini CLI, Cursor, `AI_PROFILE`), after your yes for each change |

## Modules

| Group | Files in your profile |
| --- | --- |
| Always | `AGENTS.md`, `README.md`, `meter.md` |
| Core (recommended) | `safety.md`, `language/` (one file for each language, and `tone.md`), `replies.md`, `work.md` |
| Style | `voice.md` (how you sound), `voice-samples.md` (texts that you wrote yourself) |
| Development | `architecture.md`, `preferences.md`, `develop.md` (the steps of a software project) |
| Personal | `about-me.md`: your details for documents and forms, read only when a task needs them |
| Tools | `tools/`: `local.md` (your terminal and local tools), `SDK/` (the SDKs that you use, for example the UI SDK and the AI SDK) and `MCP/` (your MCP servers) |
| Extras | `tech/` (your own projects and skills) |

## Let other skills read your profile

Set the environment variable `AI_PROFILE` to your profile folder (see [SETUP.md](SETUP.md)). A skill that has a "Your AI
profile" section finds the profile there, reads only the files that it needs and follows them. The profile's Level 5
and Level 4 rules win over the skill.

## Files

| Path | What it holds |
| --- | --- |
| `SKILL.md` | The rules for the model, the modes and the modules |
| `modes/` | One file for each mode, with its screens |
| `modules/<module>/` | `template.md` (the profile file), `interview.md` (the screens of the `new` mode), `edit.md` (the screens of the `edit` mode) |
| `pipelines/` | One file for each kind of change, `migrate.md` and `finish.md` |
| `reference/` | The screen format, the tree, the profile format and the checks |
| `checks/check.py` | The checks as a script: `python checks/check.py "<your profile>"` (Python 3, no packages) |
| `tests/` | Tests for the script: `python -B -m unittest discover -s tests` |
| `examples/Example AI Profile/` | A complete example profile for a made-up person |
| `docs/workflow.drawio.svg` | The diagram in this README (a draw.io file) |

## Privacy

PAPC keeps your profile on your computer. It does not send it to a website or a service, it does not ask for passwords,
keys or ID numbers, and it does not change the settings of your tools.
