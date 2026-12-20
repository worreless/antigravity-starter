# HELLO: Optional File-Discipline Check

This micro-task shows whether the agent can create a file, a plan, and a checkpoint. **It does not verify security, the application, independent review, or the full autonomous cycle.** For a real project you need its tests, acceptance criteria, and review gates from the shared workflow.

```prompt
Let's run a practice check of file discipline. Read the shared workflow linked from GEMINI.md/AGENTS.md. Do not run an interview and do not request private data.

Create a brief practice plan in plans/ with the goal: HELLO.md contains the line "Hello from the project". Do not overwrite existing files; if the name is taken, agree on another. This request authorizes only practice files, not production actions.

Create HELLO.md, read the result back, and compare it against the criterion. Record the verification, checkpoint, and plan summary. Explicitly note that independent review and application tests are not confirmed by this exercise. If there is a useful observation, add a short retrospective. Show the created files; no commit/push.
```

After verification, the practice files can be deleted on separate request from the owner. Do not delete automatically and do not declare the whole environment ready just because `HELLO.md` exists.
