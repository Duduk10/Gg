---
description: Run task-reviewer, then audit its fix with fix-verifier, retrying on rejection
argument-hint: <task, file or PR to review>
---

Review and fix this: $ARGUMENTS

Follow this loop. Do not skip the audit and do not audit your own work.

1. Record the current commit as BASE with `git rev-parse HEAD`. If there are uncommitted changes, stop and ask the user to commit or stash them first.
2. Run the `task-reviewer` subagent on the task. Tell it not to commit.
3. Commit its changes on the current branch with a clear message, and record that commit as HEAD.
4. Run the `fix-verifier` subagent with the repository path, BASE and HEAD. Give it only the commits, not the reviewer's report.
5. If the verdict is APPROVE or APPROVE WITH NOTES, stop and report.
6. If the verdict is REJECT, send the verifier's findings back to `task-reviewer` as the new task, commit the result as the new HEAD, and audit again. Allow at most 2 retries. After that, stop and report what is still unresolved.
7. Report in this order: final verdict, errors fixed, regression tests added, the reviewer's assumptions, the verifier's notes. If either agent listed items under "Needs your decision" or "Assumptions", show them to the user unchanged.

Never push, merge or open a pull request unless the user asked for it.
