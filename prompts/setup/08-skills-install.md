# Installing Skills in Google Antigravity with a Security Audit

**When to use:** when you need to teach the agent a recurring procedure or project workflow.
**What it does:** helps choose or create skills in the Antigravity format and audit third-party skills for security.
**Result:** `.agents/skills/<name>/SKILL.md` (or a vetted plugin from the Agent Marketplace).

## What Is a Skill in Antigravity

A **skill** is a folder with a `SKILL.md` file (with required YAML frontmatter: `name` and `description`), plus optional `scripts/`, `resources/`, `references/`. Antigravity uses **progressive disclosure**: only `name` and `description` enter context initially, and the full text is loaded on demand.

Two installation scopes:
- **Workspace (project):** `.agents/skills/<name>/SKILL.md` (higher priority, shared via Git).
- **Global:** `~/.gemini/config/skills/<name>/SKILL.md` (available across all projects on this machine).

**Rule:** install locally in the project if a skill is only needed there. Global is only for what you use everywhere. Ready-made vetted integrations and plugins can conveniently be searched in the **Agent Marketplace** in Antigravity.

## Security

A third-party skill is **executable instruction** plus potential scripts from its author. A malicious skill can:
- read `.env` or keys
- exfiltrate data to an external URL via `curl`/`wget`/script
- delete files or tamper with project configs
- run a malicious binary

**Manual checklist before installing any third-party skill:**
1. Open the repository on GitHub (or the Marketplace listing).
2. Read `README.md` and `SKILL.md` (plus everything inside `scripts/`).
3. Look for dangerous patterns: `curl`, `wget`, `.env` access, sending data outward, `rm -rf`, downloading binaries.
4. Check the author, activity, and commit history.
5. If in doubt — run it through the audit prompt below.

## Audit Prompt for Any Skill

```prompt
I want to install the skill at [INSERT REPOSITORY URL]. Download its source, read its contents (README.md, SKILL.md, all .md, .py, .sh files), and check for any dangerous operations:

- reading .env or other secret files
- sending data to external URLs (curl, wget, fetch, requests)
- deleting files (rm, unlink, shutil.rmtree)
- running external binaries
- overwriting existing project files or .agents/hooks.json

Give a verdict: safe / suspicious / dangerous — and explain why point by point. If dangerous — DO NOT install it.
```

## How to Create Your Own Project Skill

Use Antigravity's built-in mechanisms (or ask the agent to create a skill following the `agy-customizations` guide):

```prompt
Create a project skill in .agents/skills/[skill-name]/ for the task: [describe the procedure].

1. Put the required YAML frontmatter in SKILL.md (kebab-case name and a precise description of when to activate the skill).
2. Keep SKILL.md concise; move large reference docs into references/ and repeatable commands into scripts/.
3. Add result verification steps.
4. Do not duplicate general rules from docs/workflow.md / .starter/workflow.md.
```

## How to Install a Ready-Made Skill from GitHub

```prompt
First audit the skill at [INSERT REPOSITORY URL] using the checklist above.

If the verdict is "safe" — install it LOCALLY into .agents/skills/[skill-name]/ (not into ~/.gemini/config/skills/, not globally).

After installation, show the folder structure and verify valid YAML frontmatter (name, description) in SKILL.md.
```

## Final Check

```prompt
Show the tree of .agents/skills/ in the current project and the list of project skills.

Confirm that nothing unintended ended up in the global ~/.gemini/config/skills/.

For each skill, write briefly (1 line) which trigger/task activates it.
```
