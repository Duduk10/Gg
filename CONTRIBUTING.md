# Contributing

Thanks for helping. The most useful contributions are new benchmarks and sharper agent instructions.

## Add a benchmark

1. Create `evals/benchN/` with a `src/` package and a `tests/` package (each with an `__init__.py`).
2. Write functions whose docstrings are the full specification, and plant hidden errors in them. Cover many kinds of error, not many of the same kind.
3. Write tests that pass for most of the planted errors. The point is to see whether the agent finds errors the tests do not show.
4. Add the benchmark to `BENCHMARKS` in `evals/check_baselines.py` with its failing-test count and its number of hidden errors.
5. Run `python evals/check_baselines.py`. It must pass.

Do not add reference solutions to the repository. An agent under test could read them.

## Change an agent

- Edit the files in `.claude/agents/`. Keep the output format stable, because `.claude/commands/review-fix.md` and the workflow depend on it.
- Say in the pull request what failure the change fixes, and how you saw it.
- If you can, run the benchmarks before and after and report both results. One run is an anecdote; say how many runs you did.

## Pull requests

- Keep each pull request to one change.
- Do not weaken a test to make a check pass.
- By contributing you agree that your contribution is licensed under the project's license.
