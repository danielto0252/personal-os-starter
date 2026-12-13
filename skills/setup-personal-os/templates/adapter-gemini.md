# Adapter: Gemini CLI and Antigravity

Everything in this OS is plain markdown that says "the agent". This file holds the only
harness-specific wiring. If you change harness, write a new adapter beside this one.

The kit author checked these paths against the vendors' docs on 2026-12-12; they were not
re-checked on this machine. These tools change fast: if something stops loading, check their
current docs first.

## Context discovery
- **Canonical file:** `AGENTS.md`, at the root and in each module folder. There is no second
  copy under another name.
- **Gemini CLI** reads `GEMINI.md` by default. `.gemini/settings.json` in this repo sets
  `"context": {"fileName": ["AGENTS.md"]}` so it reads `AGENTS.md` instead.
- **Antigravity:** `.agents/rules/os.md` is an always-on rule that tells the agent to read the
  root `AGENTS.md` and the nearest module charter. If Antigravity already loads `AGENTS.md`
  by itself, the rule is harmless.

## Skills
- Workspace skills live in `.agents/skills/<name>/SKILL.md`. Gemini CLI and Antigravity both
  read this folder.
- Gemini CLI: skills may need to be turned on in settings (they were experimental when this
  was written). Check with `gemini skills list` or `/skills`.
- Antigravity: workflows (slash commands) live in `.agents/workflows/`. To start a ritual
  with a slash command, add a one-line workflow that says "run the kata skill".

## Workspace and trust
- Both harnesses limit file access to the open folder. Folders outside it (a synced inbox) must
  be added: Gemini CLI `context.includeDirectories` in `.gemini/settings.json`; Antigravity:
  add the folder to the workspace.
- Gemini CLI asks whether to trust a new folder. Untrusted folders skip
  `.gemini/settings.json`, so `AGENTS.md` would not load. Trust this folder.
- Settings and skills load at session start. After changing them, start a new session.
- Files ignored by `.gitignore` (`import/`) may be hidden from the agent's file tools. If so,
  the agent reads them with a shell command, with your approval. Antigravity: the related
  setting is under Strict Mode / permissions; Gemini CLI: `context.fileFiltering.respectGitIgnore`.

## Guardrails
Neither harness reads a permission file from this OS. Set them in the harness:
- Ask before running shell commands in this repo (Gemini CLI default; Antigravity: set
  terminal execution to "request review").
- Never let the agent send, post or share anything without asking (house rule 4).
