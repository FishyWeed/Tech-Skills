# Set up PAPC

This file is for people. It tells you how to get the skill, install it, use it, update it and remove it.
[SKILL.md](SKILL.md) holds the rules that a model follows.

## What you need

- A model or agent that can read and write files. In a chat with no file access, PAPC shows each file as a block that
  you save yourself.
- Python 3 only for the check script (`checks/check.py`). Without it, the model checks the profile by reading it.
- Nothing else: no packages and no network.

## 1. Get the skill

PAPC is the `PAPC` folder in the Tech-Skills repository:

```bash
git clone https://github.com/FishyWeed/Tech-Skills.git
```

## 2. Install it

Copy the `PAPC` folder to where your tool can find it. Name the copy `papc`: the Agent Skills standard needs the folder
name to match the `name` in `SKILL.md`, in lowercase letters.

| Tool | Where |
| --- | --- |
| Claude Code | `~/.claude/skills/papc/` (all your projects). Claude Code reads `SKILL.md`. |
| Any other tool | Any folder. Tell the model to read `AGENTS.md` in it. |

To check the install in Claude Code, start a new session and type `/papc`. The first screen is the menu.

## 3. Use it

1. Type `/papc`, or tell the model "Build my AI profile with PAPC".
2. Pick 1 to build a new profile. Answer each screen with a number or your own words.
3. When the profile is ready, tell each tool to read it. In a chat: "Read `<your profile>/README.md` first and follow
   it." In a tool with a global instruction file (for example `~/.claude/CLAUDE.md` for Claude Code, or a global
   `AGENTS.md`), add that line to the file.

To see or change your profile later, type `/papc` and pick "See or update my profile", or say what to change, for
example "change my English spelling to British".

## 4. Let other skills find your profile

Set the environment variable `AI_PROFILE` to the full path of your profile folder. Then restart your tools.

On Windows (PowerShell):

```powershell
[Environment]::SetEnvironmentVariable("AI_PROFILE", "C:\path\to\My AI Profile", "User")
```

On macOS or Linux, add this line to `~/.zshrc` or `~/.bashrc`:

```bash
export AI_PROFILE="$HOME/My AI Profile"
```

## 5. Update it

Get the new version (`git pull` in the repository), and copy the `PAPC` folder over your installed copy. Then run
`/papc` and pick "Migrate my profile to the latest format", if the menu recommends it.

## 6. Remove it

Delete the installed `papc` folder. Your profile stays where it is: it is a normal folder of Markdown files.
