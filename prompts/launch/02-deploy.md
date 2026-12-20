# Deploy with Readiness Checks

**When to use:** code is ready for release, there is a release owner, and a test environment exists.
**Result:** a verified release or an honest list of blockers. A reachable URL is only a smoke test, not proof of security or production readiness.

## Choosing a Platform

| Platform | Typical scenario | What to verify before deciding |
|---|---|---|
| Vercel | Frontend, Next.js, static sites | Runtime limits, pricing tier, and commercial use terms |
| Railway | App with server/DB | Resource cost, region, backup, and restore |
| Your own server | Infrastructure control | Updates, TLS, firewall, monitoring, and responsible administrator |

## Prompt for the Chosen Platform

```prompt
Prepare deployment to [Vercel / Railway / Hetzner / own server].
Do not purchase resources or publish to production without my confirmation.

1. Check the stack and the platform's current official documentation. Show the plan,
   cost estimate, region, chosen repository/branch, and configuration changes.
2. Start with preview/staging. Give instructions for signing in and connecting the repo;
   I will enter authorization and secrets myself in the dashboard/secret manager.
3. List only the NAMES of required env vars and their purpose. Do not ask for values in chat,
   do not read/print them, and do not save them to git, build logs, or the client bundle.
   Separate preview/production credentials and apply least privilege.
4. Create the necessary build/start configs. Run tests, lint/build, and the index check
   bash scripts/security-audit.sh. A zero exit code from the scanner does not replace a history audit.
5. Verify in staging: TLS, health endpoint, auth, and authorization — an anonymous user
   cannot see private data, user A cannot access user B's data, admin API is locked down.
   Check migrations and error handling. Forms/payments/emails — only in sandbox
   with test data and stubs for external deliveries.
6. If there is a DB or storage — create a separate backup and verify restore in
   isolation. Confirm migrations, rollback compatibility, previous artifact, and rollback plan.
7. Set up health monitoring and alerts, and agree on who responds to incidents.
   Enable production auto-deploy only after configuring required CI checks and branch/environment
   protection rules with release approval — not simply on every push.
8. Show a report with actual results and blockers; request permission to release.
   After approval, deploy, verify health/TLS, and run a safe smoke test.
   On failure, execute the agreed rollback and verify service recovery.
```

## Acceptance Criteria

- [ ] Link is accessible from a phone and an external network; TLS is valid.
- [ ] CI, build, and agreed auth/access tests passed; skipped checks are not reported as passed.
- [ ] No secrets in client code; prod and sandbox are separated.
- [ ] Backup/restore and rollback are verified or explicitly not applicable (e.g., static site without DB).
- [ ] Monitoring, an owner, and explicit owner approval for production are in place.

## If the Deploy Fails

```prompt
Diagnose the failure from the secrets-redacted log: [snippet].
Check the actual error, runtime versions, build/start commands, and presence of required
env vars without revealing values. Apply a minimal fix, re-run checks, and report the result.
Do not change the platform, permissions, or production data without approval.
```

Do not publish an unverified site to hit a deadline: record the blocker and a safe next step.
