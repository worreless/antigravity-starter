# execution/ - Operational Planning

A folder for weekly work: weekly plan and backlog.

## What's Inside

- `backlog.md` - undated tasks where you can drop ideas that pop up at the wrong time
- `YYYY-WNN.md` - weekly files (created as needed, by ISO week number)
- `TEMPLATE-week.md` - template for a weekly file

Monthly focus lives in `../goals/monthly.md` (not here) — so strategy and day-to-day operations don't drift apart.

## Trigger Phrases

Tell the agent — the agent does it:

| Phrase | Action |
|---|---|
| "let's plan the week" | Reads `../goals/monthly.md`, creates `YYYY-WNN.md` with daily tasks |
| "add task X" | With a specific day — into the weekly file. Without a date — into `backlog.md` |
| "what's on this week?" | Shows the current week's file |
| "weekly review" | Fills out the "Weekly Summary" section |
| "move X to next week" | Removes from the current week, adds to next week |

Full weekly planning prompt - `prompts/methodology/weekly-planning.md`.

## Rules

- No more than 5 key results per week
- Specific tasks ("write 3 posts", not "work on content")
- Weekly loop: plan → execute → review → adjust monthly goals
