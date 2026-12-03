# Tech Skills

AI skills that work with Claude Code and other AI agents. Each skill is one folder in this repository, with its own
`README.md`, setup guide and MIT license. The instructions are plain Markdown and every step is a normal script, so
any agent that can read files and run shell commands can use them.

## How the skills fit together

These skills are my own AI workflow. My AI profile is the base: one folder of my own rules that every AI tool reads
first. The skills sit on top of it, and each one does one job.

![How the skills fit together: the AI profile is the base, CTX-PLINE keeps the project memory and the skills run on top](my-ai-workflow.drawio.svg)

### The folders

```
My AI Profile/                 the base: every AI tool reads it first (AI_PROFILE points here)
├── AGENTS.md                  points any agent to README.md
├── README.md                  the read steps and "which file owns what"
├── meter.md                   the 5 levels: how strict each rule is
├── safety.md                  the rules that must never break
├── language/
│   ├── english.md             how I write in English
│   └── tone.md                my tone in each context
├── voice.md                   how I sound
├── voice-samples.md           posts that I wrote myself
├── replies.md                 how replies look
├── work.md                    how to do the work
├── architecture.md            how my code is structured
├── preferences.md             how my products behave
├── develop.md                 the steps of a software project
├── tools/
│   ├── README.md              which tool file to read for which task
│   ├── local.md               my terminal (PowerShell on Windows) and local tools
│   ├── SDK/                   one file for each SDK that I use
│   └── MCP/                   one file for each MCP server that I use
├── about-me.md                my details for documents
├── update-profile.md          how to find new things about me
└── tech/                      my own skills: this repository
    ├── PAPC/                  1. builds, checks and updates the profile
    ├── CTX-PLINE/             2. the memory of each project
    ├── TidyLint/              3. cleans up code
    └── DocPC/                 4. builds documents
```

### How I built it

I started with my AI profile: one folder of rules for safety, writing, tone, replies, work and code structure. Each
rule has a level from 5 (never break it) to 1 (a small wish), and each rule lives in one file. Any model in any tool
can read it, because it's plain Markdown.

Then I made the skills, one at a time:

- **CTX-PLINE** keeps the memory of each project, so a new session starts with what the last one decided.
- **DocPC** builds my assignment documents from source files, so I can rebuild them at any time.
- **TidyLint** cleans up my code after a batch of features, with no change in what the code does.
- **PAPC** turns the way I built my profile into an interview, so anyone can build their own.

Last, I connected them. Every skill now finds my profile through the `AI_PROFILE` variable and follows its rules.

### How I use it

1. **Once:** I build my profile with PAPC, set `AI_PROFILE` and point my AI tools to the profile (`/papc connect`).
2. **At the start of a session:** my AI tool reads the profile, and CTX-PLINE loads the memory of the project.
3. **While I build:** the model follows my profile. Before each task, CTX-PLINE recalls the decisions that apply.
4. **After a batch of features:** TidyLint cleans up the code.
5. **When I need documents:** DocPC builds them from the project.
6. **At the end of a session:** CTX-PLINE saves what the session decided and learned.

## Skills, in the order to set them up

| Step | Skill | What it does | Details |
| --- | --- | --- | --- |
| 1. First: the base | [PAPC](../PAPC/) (Personalized AI Profile Composer) | Builds, updates and checks your own AI profile: a folder of plain Markdown rules that any AI model reads first (safety, language and tone for each language, replies, work habits), with a 5-level strictness meter. It runs as fixed interview screens with numbered options and shows the tree of your profile at every step. Other skills can read the profile through the `AI_PROFILE` variable. | Platform: any<br>Needs: a model or agent that can read and write files; Python 3 only for the check script; no packages<br>Start: `/papc` in Claude Code, or `AGENTS.md` for other agents<br>[README](../PAPC/README.md) · [Setup](../PAPC/SETUP.md) · [License](../PAPC/LICENSE) |
| 2. In every project | [CTX-PLINE](../CTX-PLINE/) (Context Pipeline) | Session memory for software projects, for any model in any tool. It keeps decisions, facts, tasks and issues as plain files in the project, and gives each new session only what it needs. | Platform: any system with Python 3<br>Needs: no packages, no network, no model calls<br>Tools: Claude Code, Gemini CLI, Codex, any tool that runs shell commands<br>[README](../CTX-PLINE/README.md) · [Setup](../CTX-PLINE/SETUP.md) · [License](../CTX-PLINE/LICENSE) |
| 3. When you write code | [TidyLint](../TidyLint/) | Cleans up the code of any project with no change in behavior: format and lint, merge duplicates into reusable modules, split big functions and files, remove the signs of generated code and comments that only repeat the code. It proves each pass with the project's checks and a behavior snapshot. | Platform: any system with Git and a POSIX shell (Git Bash on Windows)<br>Needs: the project's own formatter, linter and tests (it suggests standard ones if there are none)<br>Start: `/tidylint` in Claude Code, or `AGENTS.md` for other agents<br>[README](../TidyLint/README.md) · [Setup](../TidyLint/SETUP.md) · [License](../TidyLint/LICENSE) |
| 4. When you need documents | [DocPC](../DocPC/) (Document Pipeline Composer) | Builds graded assignment documents (proposals, reports, meeting minutes, progress sheets, filled forms) from source files: text scripts, editable draw.io diagrams, Word assembly with the lecturer's cover, and checks. You can rebuild a document at any time. | Platform: Windows with Microsoft Word and Excel (some steps work anywhere)<br>Needs: Node.js 18 or later, Microsoft Edge<br>Start: `/docpc` in Claude Code<br>[README](../DocPC/README.md) · [Setup](../DocPC/SETUP.md) · [License](../DocPC/LICENSE) |

## Get the skills

### Recommended: let your AI set it up

Paste this into your AI tool (Claude Code, Codex CLI, Gemini CLI, Cursor or any agent that can run commands):

```text
Read https://github.com/FishyWeed/Tech-Skills and set up the skills for me.
Follow https://raw.githubusercontent.com/FishyWeed/Tech-Skills/main/.github/SETUP.md
```

It checks your computer, gets the skills and asks which ones you want: your AI profile first (PAPC, the base), then
the optional skills (CTX-PLINE is recommended too). It asks before each change outside the skills folder, and it never
asks for a password. The steps are in [SETUP.md](SETUP.md).

### By hand

```bash
git clone https://github.com/FishyWeed/Tech-Skills.git
```

Then follow the `README.md` in the folder of each skill that you want, in the order of the table above. It has the full
details and the install steps.
