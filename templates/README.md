# templates/ — Samples, Not Replacements for Local Rules

`GEMINI.md.tmpl` and `AGENTS.md.tmpl` are short, universal routers pointing to the shared workflow for Google Antigravity, with no placeholders or mandatory generation. Reuse existing project sources instead of running a questionnaire just to fill a template.

The `.starter/workflow.md` link targets the root of an installed project. Inside the cloned starter repo, root instructions link to `docs/workflow.md`. Verify the path before copying a sample manually.

The installer appends managed links into the selected root rule files while preserving their existing content. Do not replace existing `GEMINI.md`/`AGENTS.md` files with these templates. Existing templates are conservatively skipped by the installer; review updates manually.

`hooks.json.example` is a reference sample of lifecycle hooks for `.agents/hooks.json` in Google Antigravity format (`Stop` and `PreToolUse` events, strict camelCase JSON on stdin/stdout; both hooks are disabled via `"enabled": false`, and `./scripts/notify-stop.py` and `./scripts/safety-gate.py` must be written and tested separately). Before enabling, verify the current Antigravity hooks contract: user and workspace `PreToolUse` hooks fail open on script errors and do not replace the sandbox or access controls.

`mcp_config.json.example` is a reference sample MCP configuration for `~/.gemini/config/mcp_config.json` (global) or `plugins/<name>/mcp_config.json` (plugin-scoped). Supports Stdio and Streamable HTTP (`url`). Never hardcode literal tokens or use unpinned `latest`: pin exact package versions.

The installer does not activate hooks or MCP, change permissions/sandbox settings, or run git commit/push.
