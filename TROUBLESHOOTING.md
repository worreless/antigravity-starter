# TROUBLESHOOTING

Common setup and workflow issues when using **Google Antigravity** (App, IDE, extensions, and `agy` CLI). Always verify current documentation at [antigravity.google](https://antigravity.google) and [Support](https://antigravity.google/support).

## Installation and Sign-In

### `npm : File npm.ps1 cannot be loaded` (Windows)

PowerShell Execution Policy is blocking scripts. In an elevated PowerShell prompt:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Confirm, restart PowerShell, and retry the command.

### Model Access or Quota Issues

Usually one of:
1. The selected model is unavailable on your current plan (check plan availability in the [Antigravity models docs](https://antigravity.google/docs/models.md)).
2. Your quota is exhausted or your session expired — sign back in to your Google / Workspace account in Antigravity.
3. Wrong editor extension — verify you have the official Google Antigravity extension or standalone Antigravity IDE/App installed.

### Network and Connectivity Errors

Check:
1. Network availability and proxy/VPN stability (if applicable).
2. Corporate firewall/proxy settings for Antigravity.
3. That local MCP servers and remote Streamable HTTP endpoints (`url` in `mcp_config.json`) are running and reachable.

### Customizations in `.agents/` or `GEMINI.md` / `AGENTS.md` Are Not Picked Up

1. Make sure `.agents/` (or `.agent/`, `_agents/`, `_agent/`) sits at the repository root (next to `.git`) or on the path from your working directory up to the root.
2. Check rule file sizes: each `GEMINI.md` / `AGENTS.md` file is capped at 24 KB, and the aggregate always-on rules budget is 20,000 tokens.
3. Validate JSON syntax in `.agents/hooks.json` and `~/.gemini/config/mcp_config.json`.
4. For skills, confirm `SKILL.md` exists with valid YAML frontmatter (`name`, `description`) inside `.agents/skills/<name>/SKILL.md`.

### Multiple Businesses — How Should I Organize `.business/`?

Two approaches:
1. **One repo per business** — recommended; each project gets its own `.business/`.
2. **Monorepo with subfolders** — `./businesses/biz-1/.business/`, `./businesses/biz-2/.business/`. Specify in each subfolder's `GEMINI.md` or `AGENTS.md` which `.business/` directory applies.

### Importing an Existing Project into the Template

Use [prompts/methodology/import-existing-project.md](prompts/methodology/import-existing-project.md) — the agent reads your existing code and populates `.business/` (or extends your existing context) from verified facts.

## Working with Antigravity

### The Agent Thinks for a Long Time or Loops

1. On complex tasks involving large context or subagents, this can be normal.
2. Check the active background tasks / subagents panel to make sure no duplicate command is running.
3. If needed, stop execution and rephrase the prompt more concisely and specifically.

### The Agent Loses Focus or Misunderstands the Task

Signs: vague answers, wrong edits, mixing up files.
Causes:
1. Context is too long — run `/compact`.
2. Prompt is too vague — add specifics: files, examples, and acceptance criteria. For complex tasks, use `/plan` or `/grill-me`.
3. It did not read `.business/INDEX.md` or the active plan — start with "first read `.business/INDEX.md` and `plans/[file]`".

### Hooks Are Not Firing

1. In `.agents/hooks.json`, verify the hook does not have `"enabled": false`.
2. Remember: all stdin/stdout keys in Antigravity hooks use strict **camelCase JSON** (protojson). Schema errors, non-zero exit codes, or invalid JSON **fail open** (logged, without blocking the tool call).
3. `command` runs with its working directory set to the folder containing `hooks.json` (e.g., `.agents/`).

### Should I Bypass or Weaken the Sandbox?

Do not weaken the sandbox or disable confirmations unnecessarily.

The starter does not enable bypass modes. For autonomous work, bound the local scope, restrict access, and use a test environment. User and workspace `PreToolUse` hooks fail open on script errors and do not replace the sandbox or OS permissions.

A Git commit only tracks committed code — it does not undo payments, sent messages, leaked secrets, or deleted production databases.

### Antigravity Surfaces

The shared workflow works across **Google Antigravity** surfaces (App, IDE, VS Code/JetBrains/other extensions, and `agy` CLI): root `GEMINI.md` and `AGENTS.md` route to `docs/workflow.md` (or `.starter/workflow.md`). UI behavior, built-in browser, notifications, and subagents may differ across surfaces.

### Voice Input Is Not Working

**Wispr Flow** (paid, Mac + Windows) — [wisprflow.ai](https://wisprflow.ai).
**Super Whisper** — alternative for Mac.
**Built-in fallback:** Mac — System Settings → Keyboard → Dictation. Windows — `Win + H`.

If Wispr does not launch on Mac, check permissions: System Settings → Privacy → Microphone + Accessibility.

## Git and Deploy

### `git commit` says "please tell me who you are"

`user.name` or `user.email` is not configured. Set them locally for the repo:

```bash
git config user.name "Your Name"
git config user.email "email@example.com"
```

### Accidentally Committed `.env`

Immediately:
1. `git rm --cached .env`
2. Ensure `.env` is listed in `.gitignore`.
3. `git commit -m "remove accidentally committed .env"`
4. **If already pushed to a public repo, rotate every key** that was inside `.env`. Treat them as compromised.

For deploy and payments, see `prompts/launch/`.
