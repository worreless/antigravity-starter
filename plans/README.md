# plans/ — Execution Memory

Always reuse an existing active plan first, even if it lives in `architecture/10-implementation-plan.md` rather than `plans/`. Do not create a duplicate. If no plan exists: one plan covers one agreed outcome (not necessarily one feature) and spans all phases until done. File naming: `YYYY-MM-DD-name.md`, based on [TEMPLATE.md](TEMPLATE.md).

Read the shared workflow via root `GEMINI.md` or `AGENTS.md`: `docs/workflow.md` in the cloned starter, `.starter/workflow.md` in an installed project. Do not duplicate the architecture here — link to its canonical path.

Before execution: independent plan review → judge decisions on findings → fixes → owner approval. Then the agent autonomously works through all approved phases: implement, test, independent review, judge, fix, re-verify, checkpoint. No mandatory reviewer or finding quotas.

Mark phases `[x]` only when criteria are verified. Checkpoints record commands and check outputs, review decisions, remaining work, blockers, and the next step. On session resume, reconcile the checkpoint against actual files first. Stop on limits or authority boundaries; plan approval does not authorize production actions.

Close the plan after final integrated verification. List unfinished and unverified items explicitly. Existing plans and templates are never overwritten during installation.
