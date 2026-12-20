# Lifecycle Hooks (`.agents/hooks.json`)

**When to use:** optionally in Google Antigravity. This is not a mandatory setup step.
**What it does:** runs local commands on agent lifecycle events (for example, a sound notification on `Stop`, checking dangerous commands on `PreToolUse`).
**Result:** `.agents/hooks.json` and a verified local handler script.

## Problem It Solves

You kicked off a task and stepped away. The agent finished, and you're still waiting. A `Stop` hook can play a system sound when the execution cycle ends.

## Important Antigravity Hook Details

- Configuration lives in `.agents/hooks.json` (relative paths in `command` resolve relative to the `.agents/` folder).
- Supported events: `SessionStart`, `PreToolUse`, `PostToolUse`, `PreInvocation`, `PostInvocation`, `Stop`.
- Only `"type": "command"` is supported.
- All input/output JSON keys use strict **camelCase** (protojson). The script must output valid JSON to `stdout`: for `Stop` — for example, `{"decision": "stop"}` (any value other than `"continue"` lets the agent finish).
- On error, timeout, or invalid JSON, user and project hooks run in **fail-open** mode (the error is logged, the cycle is not blocked).

## Prompt

```prompt
Configure a sound notification on the Stop event in .agents/hooks.json:

1. Check templates/hooks.json.example in this project for the structure.
2. Create a small script .agents/scripts/notify-stop.py (or a platform equivalent) that plays my OS system sound and outputs valid JSON {"decision": "stop"} to stdout.
3. Add a named hook to .agents/hooks.json (do not overwrite any existing hooks). If the file already exists, show only the block being added.
4. Do not change permissions/sandbox and do not add third-party commands without checking.
5. Test the script manually (passing empty JSON `{}` to stdin) and verify it returns valid JSON and exit code 0.
```

## Verification

Give any micro-task ("calculate 2+2 and nothing else"). When the agent finishes its turn, the sound should play.

If it doesn't fire:
- Check that system sound isn't muted
- Check that the hook in `.agents/hooks.json` does not have `"enabled": false`
- Check the JSON syntax and that the script prints **only** valid JSON to `stdout`
