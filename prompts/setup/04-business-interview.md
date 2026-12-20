# Clarify Missing Business Context

Optional step. Use when the current task lacks information, not just because the questionnaire folder is empty. The shared workflow is linked from `GEMINI.md`/`AGENTS.md`.

```prompt
Help clarify [idea/goal]. First read the already available context and the current request. If architecture, code, or a plan exists, use them; if there is no idea yet, help choose a problem to validate. Do not ask questions whose answers already exist.

Clarify only what changes the next decision: user, problem, desired outcome, constraints, validation criteria. Offer options when helpful, but do not treat hypotheses as facts. There is no fixed number of questions or mandatory interview blocks.

Before writing to .business, check ignore rules and tracking.
First find any existing business index/context from the idea or architecture and append to it instead of creating a second .business. Use a minimal INDEX.md only if no suitable source exists. In the starter clone, first agree on protecting tracked placeholders; do not record private data until verified. In the chosen source, record facts, sources, hypotheses, and the next step without overwriting existing context. Expand the structure only as needed. Do not invent economics, customers, or metrics; mark unknowns explicitly.

Show the next validation check or plan, not a full questionnaire just to fill space. Code, configuration, and external actions are out of scope for this task.
```
