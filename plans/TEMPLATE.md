# Plan: [agreed outcome]

Use this template only when no active outcome plan exists, including plans inside architecture docs. Do not create a second status source.

Date: [YYYY-MM-DD]
Status: draft / in review / approved / in progress / blocked / completed
Owner and implementer: [who]
Approval: [by whom, when, which version/scope; do not start implementation before approval]

## Goal and Context
- Who it is for, what problem it solves, and the measurable outcome:
- Fact sources and business context; keep hypotheses separate:
- Canonical architecture: [path; do not copy here]
- What already exists; dependencies:

## Boundaries and Authority
- In scope / out of scope:
- Allowed files, environments, and actions:
- Separate approvals (production, deploy, migrations, external actions, commit/push): [none by default]
- Time, budget/token, and retry limits: [agree before starting]
- Stop conditions and rollback method:

## Plan Review and Judge
- Independent reviewer/session and lenses checked:
- Finding → evidence → judge decision (accept / reject / defer) and rationale → fix:
- Open questions and launch impact:

## Phases to the Full Outcome

Add as many phases as needed for the full outcome. Approval covers this entire scope, not just the first phase.

For a new product, the first phase should be a useful end-to-end scenario through real layers, not a throwaway stub. For new behavior, write a failing test first, then code. Run an integration check after merging each phase's edits.

### [ ] Phase: [outcome]
- Actions, dependencies, and file ownership:
- Acceptance criteria and verifiable scenarios:
- Test/build/lint commands and expected output:
- Independent review → judge → fixes → re-checks:
- Evidence verifying criteria:

## Checkpoint — Update After Each Phase and Before Pausing
- Timestamp, current phase, actual file state:
- Completed and verified (commands, outputs, links to safe logs):
- Who performed independent review; judge decisions:
- Remaining, unverified, blockers, limits consumed:
- Exact next step and required permissions:
- Active processes/agents: identifier, task, directory, status, how to check before restarting:

## Final Acceptance
- [ ] All phases and criteria completed
- [ ] Integrated result verified; commands and actual outputs recorded
- [ ] Accepted findings fixed and re-verified
- [ ] Architecture and context updated where decisions changed
- [ ] No unapproved changes or external actions

## Summary
- Fully delivered: yes / no / partially
- What works and how it was verified:
- What was not done or not verified and why:
- Residual risks and backlog:
- Lessons / link to retrospective if useful:
