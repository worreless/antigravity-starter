# AUTOPILOT: Adaptive Start and Continuation

This is a quick-reference note, not a command to run an interview on every message. The shared rules live in [docs/workflow.md](docs/workflow.md); after installation into an existing project, they live in `.starter/workflow.md`.

1. Read the request and available context. Identify the entry state: **no idea / idea / architecture / code / continuation**. If the entry state is obvious, do not ask again.
2. Propose the most useful next deliverable: idea validation, boundary clarification, architecture audit, code change plan, or continuing an active plan.
3. Reuse the existing business index or idea context instead of creating a duplicate. Only start a minimal index if none exists. Before filling `.business/`, check privacy: in a cloned template it contains tracked placeholders, not a protected private store.
4. Locate the canonical architecture document and existing plan (including plans inside architecture docs) instead of creating duplicates. If no plan exists, draft a full outcome plan; run an independent review and judge triage, then obtain owner approval.
5. Execute all approved phases: implement → test → independent review → judge → fix → re-verify → checkpoint. Stop on limits, blockers, or authority boundaries — not at every phase transition.

Progress lives in the active plan: done, verified, remaining, blocker, and next step. Legacy fields like `completed` and `last_completed_step` do not trigger a workflow and do not replace checking actual state.

No fixed interview, HELLO task, hooks/skills/MCP setup, or IDE change is required. Do not overwrite user instructions. Do not automatically run commit, push, or deployment. Autonomy within an approved plan does not grant production access.
