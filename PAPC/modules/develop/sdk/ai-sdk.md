<!-- Owns: when and how to use this SDK. Path: tools/SDK/AI/ai-sdk.md. Read: only when develop.md says so. Before you write
it, check the current version on npm and update the "Checked on" line. Leave this comment out of the written file. -->
# AI SDK (Vercel)

Read this file when a project has an AI feature, or when I ask for one. `develop.md` tells you when.

The AI SDK (package `ai`) connects an app to AI models from many providers through one API. AI SDK UI adds the
front-end hooks: `useChat` (chat), `useCompletion` (text completion) and `useObject` (streamed structured data).
It also handles tool calls, agents, saved chats and streams that continue after a reload.

Checked on 2026-11-27: version `ai` 7.0.183.

## Supported front ends

React (`@ai-sdk/react`, also Next.js and Expo), Svelte (`@ai-sdk/svelte`, also SvelteKit), Vue (`@ai-sdk/vue`, also
Nuxt) and Angular (`@ai-sdk/angular`). SolidJS has a community package.

## When to use it

- Level 2: If a project has a user interface, look for features that an AI model can power. Examples are chat, text
  generation, streamed answers, structured data from a model, tool calls and agents.
- Level 2: Suggest these features to me in the plan step. Do not add an AI feature that I did not ask for
  (`work.md`).
- Level 3: If a project has an AI feature, build it with the AI SDK. Do not write your own streaming or provider code.
- Level 2: Do not add the AI SDK to a project that has no AI feature.

## How to use it

- Level 3: Before you write code, read the current AI SDK documentation and check the latest version on npm. The API
  changes between major versions, and older guides use names that no longer work.
- Level 4: Keep API keys in the `.env` file and call the model only from server code. Never send a key to the
  browser.
- Level 3: Keep the model name and the provider in a config file, so that I can change them in one place.
- Level 3: Put the AI code in its own feature folder: the server route, the prompts and the components.
- Level 2: Tell me the cost of the model and set a limit on requests before the feature goes to production.
