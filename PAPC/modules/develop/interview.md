# develop: interview

The `develop` module makes `develop.md` (the order of work in a software project) and the `tools/SDK/` folder (one file for
each SDK, in a folder that names what it does). The breadcrumb is **New › develop · question <N> of 3**. The tree is
the full tree, with `develop.md` marked `[>]`. While you build `tools/SDK/`, show only that folder in the tree.

## Screen N-D1: do you build software

Question: "Do you build software projects with AI?"

1. Yes (recommended if `work.md` has code rules)
2. No: leave this module out

## Screen N-D2: your tools for each step

Question: "Which tools do you use in these steps? Pick all that you have."

1. Session memory for projects (for example CTX-PLINE): load at the start, save at the end
2. A code cleanup tool (for example TidyLint): after a batch of features
3. A document tool (for example DocPC): for project documents
4. None of these
5. Other: write the tool and the step

Fill the steps of the template with the tools that the person picked. For a step with no tool, use the text without a
tool.

## Screen N-D3: SDKs

Question: "Which SDKs should an AI think about for projects with a user interface?"

1. UI SDK (Vercel Labs): interface behaviors and components that agents can read and drive
2. AI SDK (Vercel): calls to AI models, chat and streamed answers
3. None for now (recommended if unsure)
4. Other: write the SDK, what it does and when to use it

For 1 and 2, copy the file from `modules/develop/sdk/` into `tools/SDK/<folder>/` (UI SDK: `tools/SDK/Interface/ui-sdk.md`;
AI SDK: `tools/SDK/AI/ai-sdk.md`). Before you write it, check the current version on npm and update its "Checked on" line. If you
cannot check it, keep the line and say so. For 4, ask what it does, which folder name fits ("Interface", "AI", "Data"
or a new name), and when and how to use it. Then write a file in the same form as the files in `modules/develop/sdk/`.

Each SDK file gets a row in the "SDKs" table of `develop.md` and in the table of `README.md`.
