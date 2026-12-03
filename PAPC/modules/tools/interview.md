# tools: interview

The `tools` module makes `tools/local.md`: the terminal that a model uses on each of the person's computers, and the
local tools and commands that it can use. The base module writes the index `tools/README.md`. The breadcrumb is
**New › tools · question <N> of 2**. While you build `tools/`, show only that folder in the tree.

## Screen N-O1: your terminal

Before the screen, find the operating system of this computer. Ask the question once for each system that the person
uses (screen option "Other system").

Question: "Which terminal should an AI use on <operating system>? Pick one, or more than one: the first one is the
default, and an AI uses the others only for the job that you name."

Options for Windows:

1. PowerShell (recommended): built in, and runs Windows tools and scripts
2. Git Bash: for tools that need a POSIX shell (grep, sed, bash scripts)
3. Command Prompt (cmd)
4. WSL (Linux on Windows)
5. Other: write the terminal
6. Other system: I also use macOS or Linux

Options for macOS:

1. zsh in Terminal (recommended): the default shell of macOS
2. bash
3. Other: write the terminal or the shell (for example iTerm2 or fish)
4. Other system: I also use Windows or Linux

Options for Linux:

1. bash (recommended)
2. zsh
3. Other: write the shell (for example fish)
4. Other system: I also use Windows or macOS

For a second or third pick, ask: "When should an AI use <terminal>?" (for example "only for tools that need a POSIX
shell"). Write one rule for each system, as the template shows. Suggest Level 3.

## Screen N-O2: your local tools

Question: "Which tools or commands do you want an AI to know about? For each one, write the name, what it is for and
the command."

1. Write my tools: one per line, as `<name> | <what it is for> | <command>`
2. None for now (recommended if unsure)

Show the table back before you write it. Do not run any of the commands. Do not write a password, a key or a token
into a command: if a command needs one, write the name of the environment variable that holds it.
