# task-reviewer

Two Claude Code subagents that review a task, fix its errors, and then have the fix audited by a second, independent agent.

| Agent | Job |
| --- | --- |
| `task-reviewer` | Reads the task, scans every function against its spec, writes a **failing regression test first**, makes the smallest fix, and re-runs the suite. |
| `fix-verifier` | Read-only auditor. Sees only two commits (before and after), re-runs the tests, checks that the new tests really fail on the old code, and looks for weakened or shadowed tests, scope creep and missed errors. |

```mermaid
flowchart LR
    A[Code with errors] --> B[task-reviewer<br/>test, then fix]
    B --> C[fix-verifier<br/>read-only audit]
    C -->|approve| D[Human reviews and merges]
    C -->|reject| B
```

## Use it

Copy the `.claude/` folder into your project, then in Claude Code:

```text
/review-fix src/payments.py
```

The command runs `task-reviewer`, commits its changes, runs `fix-verifier` on the two commits, and retries at most twice if the auditor rejects. It never pushes, merges or opens a pull request on its own.

You can also call either agent directly, for example "use the task-reviewer agent on the changes in this branch".

## Use it on GitHub pull requests (opt-in)

`.github/workflows/pr-task-reviewer.yml` runs the same loop when a maintainer adds the `ai-review` label to a pull request, and posts one summary comment.

- It needs a repository secret named `ANTHROPIC_API_KEY`. API usage is billed to that key.
- Fork pull requests are skipped, because forks get no secrets and must not get write access.
- **Status:** the workflow follows the documented `claude-code-action@v1` inputs, but it has not yet been run on GitHub. Treat it as unverified until you have run it once.

## Benchmarks

`evals/` holds three small suites. Each has source code with hidden errors and a test suite that catches only a few of them, so an agent has to find the rest from the docstrings.

| Suite | Hidden errors | Failing tests at start | Kinds of error |
| --- | --- | --- | --- |
| `bench1` | 5 | 4 | wrong initial value, off-by-one, unreachable branch, empty input, text normalization |
| `bench2` | 8 | 1 | SQL injection, path-prefix bypass, shared mutable default, unsorted input, integer division |
| `bench3` | 10 | 1 | pagination, duration parsing, rounding, truncation, ordering, thread safety |

`python evals/check_baselines.py` checks that every suite still starts in its expected broken state. CI runs it on every push.

Results from one run per suite, with the agent definition as it was at the time:

- `bench1`: 5 of 5 errors found and fixed. This run predates `fix-verifier`, so it was checked by hand, not by the auditor agent.
- `bench2`: 8 of 8 found and fixed, audit approved with notes (one note: the SQL placeholder style assumes a sqlite-like driver).
- `bench3`: 10 of 10 found and fixed, audit approved with notes. The auditor caught a real mistake by the fixer, a new test that silently replaced an existing test of the same name. That check is now part of both agent definitions.

**Limits you should know about**

- Three suites and one run each is too little to say how reliable the agents are in general.
- Both agents are the same model, so the audit is an independent look, not an independent mind. A human should make the final call.
- A thread-safety fix (`Counter` in `bench3`) could not be proven by a test, because the race does not show up under the interpreter lock. The fixer reported this honestly; the lock rests on the docstring.
- The reviewer records its assumptions (for example the SQL placeholder style) in its report. Read them.

## Bug hunt (game)

[`games/bug-hunt/`](games/bug-hunt/) is a small browser game built on the same idea: find the one line that breaks a function's spec. Open `games/bug-hunt/index.html` in a browser to play.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0). Free for any noncommercial purpose; selling it or using it in a commercial product needs separate permission. This is a source-available license, not an open-source one. See [LICENSE](LICENSE).
