# Testing a Website in a Browser (Built-in Browser / Playwright MCP)

**When to use:** there is a working site and owner permission to test it.
**Result:** verified browser scenarios and a report with screenshots.

In Google Antigravity, first check whether the **built-in Browser subagent** fits your needs (available out of the box via `/browser`) — for most UI checks, a separate MCP is unnecessary. Connecting Playwright MCP makes sense if you specifically need headless/scripted runs or MCP-specific capabilities.

## Option A. Built-in Browser Subagent

```prompt
Open the agreed local test site [URL] using the built-in Browser subagent.
Confirm it is a test environment. Until sandbox status is confirmed, run read-only checks only:
open the main pages, check layout and console errors, and take screenshots.
Do not submit forms, trigger payments, or create accounts without explicit permission.
```

## Option B. Connecting Playwright MCP (`mcp_config.json`)

```prompt
Connect the official Microsoft Playwright MCP: package @playwright/mcp,
source https://github.com/microsoft/playwright-mcp.

1. Check Microsoft's current instructions and the MCP schema in Antigravity (https://antigravity.google/docs/mcp.md).
2. Before running the package, inspect source code, install scripts, dependencies, and permissions.
   Propose an exact version to pin; do not use an unverified latest tag.
   An audit lowers risk, but does not prove safety.
3. After my confirmation, add the connection following templates/mcp_config.json.example
   in ~/.gemini/config/mcp_config.json (globally) or in plugins/<name>/mcp_config.json (in a plugin).
   Do not overwrite an existing file. Do not put literal tokens: use env variables.
   We do not publish local mcp_config.json to Git.
4. Use a separate test browser profile without personal cookies or production sessions.
   Restrict allowed origins and network access; MCP and localhost are not a sandbox by themselves.
5. Open the agreed local test page, take a screenshot, and show the available
   tools from the actual connection. Do not declare installation successful without verification.
```

## First Automated Test

```prompt
Test the agreed test site (e.g., http://localhost:3000).

1. Confirm this is our environment and describe its dependencies. Localhost can connect
   to production DBs, payments, and external notifications.
2. Until sandbox status is confirmed, do read-only checks only: screenshots, scrolling,
   responsive layout. Do not submit forms, click "Buy", or create accounts.
3. For submission tests, you first need explicit permission, test accounts/DB, sandbox
   payments, stubs for emails/SMS/webhooks, and a cleanup plan for test records. If this is not
   confirmed, mark the scenario as NOT VERIFIED, not "works".
4. Only in a confirmed sandbox, execute the agreed scenario with dummy data
   (e.g., test@example.com), verify the result, and clean up created records.
5. Repeat allowed checks on a mobile viewport. In the report, separate passed,
   failed, and skipped; attach screenshots without personal data or tokens.
```

Do not test third-party sites without permission. Connect only the MCP servers you need: their description size and context usage scale with the number of connected servers.
