<!-- Owns: when and how to use this SDK. Path: tools/SDK/Interface/ui-sdk.md. Read: only when develop.md says so. Before you write
it, check the current version on npm and update the "Checked on" line. Leave this comment out of the written file. -->
# UI SDK (Vercel Labs)

Read this file when a project has a user interface. `develop.md` tells you when.

UI SDK (packages `@ui-sdk/*`) is a library of interface behaviors: keyboard navigation, focus, selection, dismissal,
popups and drag and drop. Each behavior also gives the ARIA that it needs. It has about 50 unstyled components, such as Dialog, Combobox,
Date Picker and Menu. An agent bridge lets an agent read the state of each component and call its actions, with no
screenshots and no clicks.

Checked on 2026-11-27: version `0.1.0-beta.17`, beta, Apache-2.0 license.

## Supported front ends

| Framework | Package | Needs |
|---|---|---|
| React (also Next.js) | `@ui-sdk/react` | React 19 or later |
| Vue (also Nuxt) | `@ui-sdk/vue` | Vue 3.5 or later |
| Svelte (also SvelteKit) | `@ui-sdk/svelte` | Svelte 5.33 or later |
| Solid | `@ui-sdk/solid` | Solid 2 |
| Web Components, or a page with no build step | `@ui-sdk/web` | Nothing |

All core behavior is in `@ui-sdk/core`. Install it with the package for the framework.

## When to use it

- Level 2: If a new project has a user interface on a supported framework, suggest UI SDK for its interactive
  components in the plan step. It is beta, so this is a big choice: let me decide.
- Level 2: If a project already uses another component library, do not change to UI SDK unless I ask.
  `architecture.md` says to reuse the existing design system first.
- Level 2: If the framework version is too old, tell me. Do not upgrade the framework only for UI SDK unless I ask.

## How to use it

- Level 3: Before you write code, read the docs in the installed package:
  `node_modules/@ui-sdk/<framework>/docs/llms.txt`, then the parts of `docs/core.md` and `docs/rendering.md` that you
  need.
- Level 3: Follow the skill in `node_modules/@ui-sdk/core/skills/ui-sdk/SKILL.md`. Do not install the skill for the
  whole computer unless I ask.
- Level 3: Use a ready-made component first. Build a new primitive from behaviors only when no component fits. Put each
  primitive in its own file.
- Level 3: The parts have no styles. Style them with the project's design system, through their attributes and CSS
  variables.
- Level 3: Test keyboard use, focus and ARIA with the UI SDK testing kit.
- Level 3: Pin the exact version in `package.json`, because the APIs can change between beta versions. Read the
  release notes before you upgrade.

## The agent bridge

`createAgent()` makes the bridge. `snapshot()` lists the components, their state and their actions. `act()` calls an
action. `registerTools` gives the same tools to a browser's built-in agent through WebMCP.

- Level 4: Without an `allow` callback, the bridge accepts every supported action. In production, always give an
  `allow` callback. Refuse actions that delete, send, pay or save, unless the user confirms them.
- Level 2: Add the bridge only when an agent must use the interface, or to test screens during development.
- Level 2: During development, an agent can test the screens through the bridge instead of browser clicks. It uses
  fewer tool calls and tokens.
