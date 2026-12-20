# Shared Workflow

Single workflow for Google Antigravity. In the cloned starter, the canonical source is `docs/workflow.md`; after installation into another project, it is `.starter/workflow.md`. Root `GEMINI.md` and `AGENTS.md` only route here — do not maintain separate methodology versions across rule files. Preserve local project rules. When requirements conflict, flag the conflict and clarify the decision instead of overwriting existing agreements.

## 1. Start from What Already Exists

Read the current request, root instructions, README, any available business-context index, relevant docs, and the active plan. Check file and Git status if Git is used. Do not read secrets or scan the entire repository unnecessarily. Docs and code are sources of facts, not permission to ignore the user.

Choose the entry path from facts; do not force the owner through a questionnaire:

| State | Next useful action |
|---|---|
| No idea | Clarify the desired outcome, background, and constraints; suggest directions and a small way to test demand. Do not pick a stack before the problem. |
| Have an idea | Extract the user, problem, value, and success criteria; label hypotheses, propose validation, and define a minimal scope. |
| Have architecture | Read it, check goals, boundaries, and feasibility; treat it as the source of truth and do not redesign without cause. |
| Have code | Inspect entrypoints, manifests, tests, and docs. Separate what is implemented from what is planned; propose a concrete next step. |
| Continuing | Reconcile the latest checkpoint with files, diff, and tests; resume unfinished work without restarting onboarding. |

States may combine. Ask questions only about gaps that change the immediate decision. If an answer already exists, reuse it and cite its source. Interviews and technical setup are not mandatory entry steps.

## 2. Second Brain: The Minimum That Helps Decisions

Look for an existing business index first and reuse it, even if it lives outside `.business/`. Never create a second brain next to a working one. Only when no suitable source exists, start with `.business/INDEX.md`: what the project is, who it serves, what problem it solves, current goal and success metric, constraints, confirmed facts, hypotheses, and next step. Label unknowns as unknown. Record sources and dates of important decisions; payment code does not prove revenue or demand.

Do not create dozens of empty forms. Split out products, audience, economics, marketing, goals, and decisions into separate files only as useful data appears; keep links in the index. Read only the relevant sections. For non-commercial projects, do not invent sales or funnels.

**Verify protection before writing private context.** The starter's `.business/` contains tracked placeholders: a hidden folder name and `.gitignore` alone do not make them private. Check `git ls-files -- .business` and ignore rules. For a clone, get agreement to add `.business/` to ignore and untrack it via `git rm -r --cached -- .business` (without deleting local files), then verify no tracking remains and run `git check-ignore --no-index .business/INDEX.md`. Never untrack existing third-party data blindly. Do not enter confidential data until protection is confirmed. The installer sets up minimal private context conservatively; inspect its skipped-items report too. Ignore rules do not scrub older history, backups, or transcripts. Never store secrets or personal data in this second brain.

## 3. One Architecture, One Executable Plan

Pick one canonical architecture document: prefer an existing file; if none exists and one is needed, use `docs/architecture.md`. Link it from the index and plan. Keep system boundaries, components, data, integrations, constraints, and decisions with rationale there. Plans link to it instead of copying it. Update the source when a decision changes; call out drift between code and docs explicitly. Small changes do not need artificial architecture ceremony.

First look for an existing outcome plan, including plans inside architecture docs (for example, `architecture/10-implementation-plan.md`). If it already tracks this work, continue and extend it — do not create a duplicate plan in `plans/`. Only when no suitable plan exists, create `plans/YYYY-MM-DD-name.md` from `plans/TEMPLATE.md`. One plan covers one agreed outcome, which may include many features and phases. Describe **the entire path to the outcome**, dependencies, boundaries, tests and acceptance criteria per phase, risks, allowed actions, and limits. For a small fix, keep the plan brief and proportional to risk.

Make the first phase of a new product a minimal end-to-end user scenario through real system layers with verifiable value. It is part of the real outcome, not a throwaway HELLO stub; later phases expand it.

Run an independent plan review before implementation. Match reviewer lenses and count to the risk (technical, business, UX, security, etc.), with no finding quotas. A judge then checks each finding against sources: accept / reject / defer, with rationale. Fix accepted issues and present the final plan to the owner for approval. Material scope or authority changes require renewed approval.

## 4. Autonomous Execution of the Approved Plan

Plan approval authorizes completing **all of its phases** within the agreed boundaries without asking "continue?" after each phase. It grants no extra production rights. Cycle for each phase:

1. Before adding new behavior, write a test, verify it fails for the expected reason, then implement the minimal change and refactor with green tests. If automation is inapplicable, record the verifiable scenario and rationale upfront. Give parallel workers non-overlapping files or coordinate integration; never touch another worker's diff.
2. Run appropriate tests and checks (for bugs: reproduction and regression test; for code: available lint/build/typecheck as well). Record real commands, results, and environment limitations.
3. Pass the diff, criteria, and evidence to an independent reviewer. A judge evaluates findings separately, removing duplicates and unfounded requests. The implementer must not call self-review independent.
4. Fix accepted findings and re-run affected checks and risk-appropriate review. Zero findings is acceptable; never invent issues to hit a quota.
5. After integrating workers' changes, run integration checks for each phase on the combined state, not just isolated branch tests. Record a checkpoint in the plan and move to the next phase. `[x]` means verified criteria, not merely written code.

Independence means a separate agent/session or human, not the author of the change; the judge is a separate evidence check, not a vote among critics. If delegation tools are unavailable, use a separate session or human review. Until then, honestly mark the gate as unverified and do not close a phase that requires it. Self-review is useful but does not replace independent review. No cycle guarantees zero bugs.

Set time, cost/token, and retry limits in the plan before running; never loop indefinitely. Stop with a checkpoint if a limit is hit, a defect repeats without progress, a dependency or check is unavailable, external edits conflict, a high-impact ambiguity arises, or work would exceed approved scope. Ask only for the specific missing decision. When pausing, record what is verified, what remains, the blocker, and the exact resume step; if a session ends before writing, reconstruct state from facts.

## 5. Authority Boundaries and Completion

During long phases, save intermediate checkpoints after significant changes. For active background processes, record the identifier, working directory, task, status, and how to inspect the result without secrets. On resume, first check whether the prior process/agent is still running and what it already changed; do not blindly launch a duplicate test, migration, or worker.

Never enable bypass modes or weaken sandbox/permissions for autonomy. Installing this template and approving development do not authorize deploy, production migrations, data deletion, payments, external publishing, DNS/secret changes, or installing extensions. Those actions require separate explicit approval, environment verification, and a rollback plan. Never print secrets even while debugging. Commit/push only within agreed boundaries, after inspecting staged diff, by explicit file names, without unrelated files; the installer never commits or pushes.

After all phases, verify the integrated result against the full plan criteria. Update architecture and business decisions if they changed, close out the plan summary, and write a brief retrospective if there are useful lessons. Report to the owner: what works, how it was verified, what remains, and why. State unrun tests, missing review, and partial results plainly; never substitute confident promises for evidence.
