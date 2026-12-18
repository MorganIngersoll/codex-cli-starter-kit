# AGENTS.md

## Tech Stack
- Frontend: Vue 3 / React + TypeScript + Vite (pnpm)
- Backend: Go 1.22+ / Python 3.11+ / Node.js 20+

## Engineering Discipline
- Keep changes minimal and strictly scoped to the requested task.
- Inspect existing implementations before modifying unfamiliar code.
- Reuse existing utilities, components, and CSS design tokens.
- Do not add third-party dependencies without explicit confirmation.
- Never hardcode credentials, API keys, or internal endpoints in source files.

## Verification
- After frontend changes, run the narrowest typecheck/build (e.g. `pnpm typecheck`).
- After backend changes, run the narrowest targeted unit test first.
- Do not claim completion until verification commands succeed.
