# Independent Plan Review and Judge

When: before approving a substantial plan or after changing its scope. The shared workflow is linked from the root `GEMINI.md`/`AGENTS.md`.

```prompt
Review the entire plan [path] before implementation. Read the relevant business context, canonical architecture, and actual state of code/tests. Do not repeat an interview if answers already exist.

Organize an independent review: separate subagents (`invoke_subagent`), separate sessions, or a human — not the plan's author. Choose review angles and reviewer count based on risk, with no fixed quota. Check the whole outcome and all phases: goal, feasibility, UX, security, dependencies, tests, authority boundaries, limits, rollback, and checkpoints.

Each finding needs a source/example, impact, and proposed fix. A judge evaluates validity and decides: accept / reject / defer with a reason. Do not accept everything automatically and do not invent findings just to hit a number.

Apply accepted edits to the plan, clearly highlight open decisions, and present the final version for approval. Do not start implementation. If independent review is unavailable, report it as a blocker; do not pass off self-review as independent.
```

After approval, the entire plan is executed; the same review → judge → fix → tests cycle applies to implementing each phase. Any change to production permissions must be approved separately.
