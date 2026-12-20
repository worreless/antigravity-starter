# Push Code to GitHub

**When to use:** when the project is ready to be viewed or deployed.
**What it does:** creates a private repo on GitHub, makes the first commit, and pushes.
**Result:** your code is in the cloud, viewable via a link.

## Why

GitHub = Google Drive for code, except with change history. Break something — roll it back. Without GitHub, any agent mistake can kill the project.

Three terms you need to know:
- **Repository** — the project folder in the cloud
- **Commit** — saving changes (like Ctrl+S for the entire project)
- **Push** — sending commits to the cloud

## Sign Up (if you don't have an account)

- Go to [github.com](https://github.com) and create an account
- Remember your login and password
- It's recommended to enable 2FA (in Settings → Password and authentication)

## Prompt

```prompt
Connect this project to GitHub.

1. If I don't have a repository yet — create a PRIVATE repository on GitHub. Name it after my project.
2. Make the first commit with all project code (respecting .gitignore — do not commit .env, .business/, node_modules).
3. Push to GitHub.
4. Show me the link to the repository.

If GitHub authorization is needed — explain step by step what to click.
```

## Verification

Open the repo link in your browser. See your files? Your code is safe.

## Try a Rollback (optional, but useful)

Want to make sure rollback works?

```prompt
Delete the project's main page.
```

It will delete it. Then:

```prompt
Revert the latest changes. Restore everything as it was.
```

Restored? That's all the magic of GitHub. Now you're safe — experiment boldly.

## What to NEVER Commit

Check `.gitignore`, it should include:
- `.env` and `.env.local`
- `.business/` (business context is private)
- `mcp_config.json`, `.mcp.json`, and `.agents/*.local.json` (local settings and MCP tokens)
- `node_modules/`
- API keys in code (keys belong only in `.env`)
