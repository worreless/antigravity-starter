# Antigravity Starter — for Google Antigravity

A starter template for **Google Antigravity** (App, IDE, `agy` CLI, and extensions): a lightweight project second brain, one canonical architecture document, and execution plans that the agent drives to a verified result. Works whether you have no idea yet, an idea, an existing architecture, working code, or yesterday's work to resume.

## Quick Start

You need Google Antigravity (App, IDE, extension, or `agy` CLI) installed and signed in. Git is required for cloning, and Python 3 for the installer. This template does not install Antigravity or pay for model access.

### New project: clone the template

Clone the repository into your new project folder:

```bash
git clone https://github.com/worreless/antigravity-starter my-project
cd my-project
```

Open the folder in Google Antigravity. Root `GEMINI.md` and `AGENTS.md` route to the shared rules in `docs/workflow.md`. You do not need to delete `.git` to begin.

**Protect `.business/` before filling it in:** a fresh clone contains tracked Git placeholders, not private data. Ask the agent to verify tracking, approve removing `.business/` from the Git index without deleting local files, and add an ignore rule. Finish that check **before** writing real context. See the [shared workflow](docs/workflow.md) for details.

### Existing project: install without overwriting your files

Clone the starter separately, enter its directory, and point the installer at your project. The target directory must already exist:

```bash
git clone https://github.com/worreless/antigravity-starter starter-tools
cd starter-tools
python3 scripts/install.py /path/to/my-project
```

This is a **dry-run**: review the planned changes and skipped files first. To apply:

```bash
python3 scripts/install.py /path/to/my-project --apply
```

CLI signature: `python3 scripts/install.py PATH [--apply] [--agent gemini|agents|both]`. Default is both rule files (`GEMINI.md` and `AGENTS.md`, mode `both`) in dry-run mode. For example, `AGENTS.md` only:

```bash
python3 scripts/install.py /path/to/my-project --agent agents --apply
```

The installer places the shared workflow at `.starter/workflow.md` and appends managed links to the selected `GEMINI.md`/`AGENTS.md` files without replacing existing instructions. It copies missing plan and retrospective templates. It creates a minimal private second brain only if no existing idea, architecture, or business context is found, and never creates a second `.business/` alongside one. Existing files and templates are conservatively skipped — inspect the report rather than treating a skip as an update. If a workflow or managed block conflicts, the installer stops before writing. Semantic conflicts with local rules should be resolved explicitly.

The installer **does not run git commit/push, install hooks, MCP, or skills** (`.agents/`, `~/.gemini/config/`), weaken the sandbox, or grant production access. Back up before applying; review the diff and privacy state afterwards. An existing `.business/` directory is not guaranteed safe merely because the installer ran.

## What to Ask the Agent

| Starting point | Example prompt |
|---|---|
| No idea | "I want to build a useful project in my field. Help me pick a problem and a small way to test demand." |
| Have an idea | "I want to build [idea]. Extract hypotheses and propose a minimal useful outcome." |
| Have architecture | "Read [path], check for gaps, and draft a full implementation plan." |
| Have code | "Inspect the project and tests. Propose a plan for [change]; do not restart an interview from scratch." |
| Continuing | "Continue plans/[file]. Reconcile the checkpoint with the code and checks." |

The agent uses available context first and only asks about gaps that affect the immediate decision. Unknowns are never presented as facts.

## How the Workflow Works

1. **Context:** reuse the existing business index or, if missing, start a minimal `.business/INDEX.md` — goal, user, problem, constraints, facts, hypotheses, and next step. Add other sections only when needed; never duplicate the second brain.
2. **Architecture:** one canonical document, preferably already existing. Plans link to it instead of copying it.
3. **Full plan:** continue the existing plan (including plans inside architecture docs); only create a new one if none exists. Break the entire outcome into phases with acceptance criteria, tests, limits, and permissions. Independent review (e.g., separate subagent or session) → judge evaluates findings → fixes → your approval.
4. **Execution:** once approved, the agent works through all phases without asking "continue?" after each one: implement, test, get an independent review, triage findings through a judge, fix, and re-verify.
5. **Memory:** write a checkpoint after each phase and before pausing; at the end, run integrated verification and record results, limitations, and useful lessons.

Autonomy is bounded by the plan: on a blocker, exhausted limit, or request for new permissions, the agent pauses with a specific question. Self-review does not count as independent review. The workflow reduces risk but cannot guarantee zero bugs. Deploy, migrations, and other production actions require separate explicit approval.

## Antigravity Customization

- **Rules:** `GEMINI.md` and `AGENTS.md` (discovered hierarchically from CWD up to the repo root). Per-file cap: 24 KB.
- **Skills:** `.agents/skills/<name>/SKILL.md` in the workspace or `~/.gemini/config/skills/` globally (progressive disclosure).
- **Hooks:** `.agents/hooks.json` (`SessionStart`, `PreToolUse`, `PostToolUse`, `PreInvocation`, `PostInvocation`, `Stop`). Example: [templates/hooks.json.example](templates/hooks.json.example).
- **MCP Servers:** `~/.gemini/config/mcp_config.json` (global) or `plugins/<name>/mcp_config.json` (plugin-scoped), supporting Stdio and Streamable HTTP. Example: [templates/mcp_config.json.example](templates/mcp_config.json.example).
- **Built-in slash commands:** `/plan`, `/goal`, `/compact`, `/schedule`, `/browser`, `/grill-me`, `/teamwork`, `/boost`, `/learn`.

## Repository Layout

- [docs/workflow.md](docs/workflow.md) — canonical workflow; the installer copies it to `.starter/workflow.md` in the target project.
- [GEMINI.md](GEMINI.md), [AGENTS.md](AGENTS.md) — short entrypoint rules for Antigravity.
- [AUTOPILOT.md](AUTOPILOT.md) — adaptive start quick-reference, not a mandatory setup wizard.
- `.business/` — placeholders only in the starter repo; fill with private context only after protecting it.
- [plans/](plans/README.md) — plans, acceptance criteria, review decisions, and checkpoints.
- [retrospectives/](retrospectives/README.md) — lessons learned from past sessions.
- [prompts/INDEX.md](prompts/INDEX.md) — optional task-specific prompts.
- [templates/](templates/README.md) — `GEMINI.md.tmpl`, `AGENTS.md.tmpl`, `hooks.json.example`, `mcp_config.json.example`.

## Security and Updates

Never put passwords, tokens, identity documents, or customer personal data into context. `.gitignore` does not protect already-tracked files or rewrite history. Always inspect staged diffs and history for private data before publishing. Hooks and example configs do not replace the sandbox, access controls, or checking the current Antigravity docs.

Re-running the installer is not a force update: existing templates are preserved. Diff and apply updates manually; do not overwrite your second brain, plans, or instructions with starter files.
