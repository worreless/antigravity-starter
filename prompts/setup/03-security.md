# Baseline Security Constraints

**When to use:** before working with private data and before connecting external tools/MCP.
**Result:** verified sandbox/permission boundaries, an optional `PreToolUse` hook if needed, and a local Git index check.

In Google Antigravity, baseline isolation is provided by the built-in **Terminal Sandbox** and permission prompts (as well as organizational policies, if configured). User/project `PreToolUse` hooks in `.agents/hooks.json` can additionally inspect tool calls (`"decision": "deny" | "ask" | "force_ask"`), but on script error or malformed JSON they run in **fail-open** mode and do not replace the sandbox or OS permissions.

## Prompt

```prompt
Check the project's baseline security measures for Google Antigravity:

1. Check the current guidelines at https://antigravity.google/docs/permissions.md and https://antigravity.google/docs/sandbox.md.
2. Do not weaken the sandbox or enable bypass without a separate explicit decision from the owner in an isolated environment without production secrets.
3. If needed, add a PreToolUse hook to .agents/hooks.json (following templates/hooks.json.example) that denies ({"decision": "deny", "reason": "..."}) obvious dangerous calls and direct reads of .env / keys. Preserve existing hooks; explain limitations (fail-open, indirect reads via scripts).
4. Do not read real secrets in full or in part. Values must not appear in chat, logs, or commands. The user enters them into the secret manager themselves; the agent checks only the names of required variables and whether they are set.
5. Before entering business data, exclude .business/ from the index and future commits. Do not hide Git errors. Untrack/ignore does not remove data from history.
```

## Safe Verification

Use a throwaway test folder and a dummy `.env` with no secrets. Test the `PreToolUse` script manually via `stdin` by feeding synthetic `toolCall` JSON without running destructive commands on the project. Expect `{"decision": "deny", ...}` or `{"decision": "ask", ...}` for dangerous calls. Do not test sending real data.

## Commit Checks

- `python3 scripts/check_secrets.py --staged` scans added/modified index blobs, not working-tree files. Deletions are allowed. Spaces and newlines in filenames are handled via Git NUL delimiters; finding contents are not printed.
- `bash scripts/security-audit.sh` scans the **entire index**, including scripts/hooks/tests. Locally, stage only intended files by name first. CI scans the checkout.
- `.env` and `.env.*` are forbidden; only `.env.example` and `.env.sample` are allowed by name, and their contents are still scanned. Use empty values, `<YOUR_API_KEY>`, or `${YOUR_TOKEN}` — not real or realistic-looking keys. `mcp_config.json`, `.mcp.json`, `.agents/hooks.local.json`, `.claude/settings.local.json`, `credentials.json`, and `.pem`/`.key` files are also not meant to be published.
- For the Git pre-commit hook, first check `git config --get core.hooksPath` (exit code 1 means not set) and `git rev-parse --git-path hooks`. Inspect any existing `pre-commit`. Only if none exists, manually install the sample and make it executable. If one exists, coordinate integration rather than overwriting it.
- Run `python3 -m unittest discover -s tests -p 'test_*.py' -v`.

Exit code 0 means only that no known heuristics matched. It is not a complete audit of secrets, personal data, dependencies, or history. Findings are reported by scanned blob number without line, value, or filename; investigate them locally and do not publish raw Git output. On error, the scan exits non-zero.
Publishing requires a separate history audit and manual review; for a real leak — revoke/rotate the key first, then perform coordinated cleanup.
