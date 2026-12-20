# Task-Specific Prompts

Not a mandatory setup sequence. Pick what you need, plug in your context, and hand it to the Google Antigravity agent. First, the agent uses already available documents, code, and checkpoints instead of running an interview.

The shared workflow is linked from the root `GEMINI.md`/`AGENTS.md` (`docs/workflow.md` in the clone, `.starter/workflow.md` after installation). Prompts do not override these rules and do not grant additional permissions.

## Context and Work

| Need | Prompt |
|---|---|
| Clarify missing context | [Business Context](setup/04-business-interview.md) |
| Connect rules while preserving your own | [GEMINI.md and AGENTS.md](setup/05-gemini-md-generation.md) |
| Add missing plan templates | [plans/](setup/06-plans-folder.md) |
| Practice check for file discipline, not the whole system | [HELLO](setup/07-test-cycle.md) |
| Independent review and judge | [Plan Critique](methodology/plan-critique.md) |
| Check risks without a findings quota | [Stress Test](methodology/10-reasons.md) |
| Understand existing code | [Import Project](methodology/import-existing-project.md) |
| Connect goals and weekly tasks | [Weekly Planning](methodology/weekly-planning.md) |

## Optional Environment Setup

These instructions depend on the Google Antigravity surface and version. Check the current format, permissions, and implications before applying; the installer does not run them.

- [Voice and Screenshots](setup/01-voice-screenshot.md)
- [Lifecycle hooks (`.agents/hooks.json`)](setup/02-hooks.md)
- [Security Settings](setup/03-security.md)
- [Skill Audit and Installation (`.agents/skills/`)](setup/08-skills-install.md)
- [Playwright MCP and Browser Checks](setup/09-playwright.md)

## External Actions — Only with Separate Authorization

- [GitHub](launch/01-github.md)
- [Deploy](launch/02-deploy.md)
- [Payments](launch/03-payments.md)

Having a prompt or an approved development plan does not authorize publishing, deployment, charging money, or production migrations. Confirm the action, environment, and boundaries before executing.
