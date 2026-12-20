"""Check that every benchmark still starts in its expected (broken) state.

Each benchmark ships source code with hidden errors and a test suite that only
catches a few of them. This script runs each suite and fails if the number of
failing tests changes, so a benchmark cannot drift silently.

Usage: python evals/check_baselines.py
"""

import re
import subprocess
import sys
from pathlib import Path

# name -> (failing tests expected at baseline, hidden errors in the source)
BENCHMARKS = {
    "bench1": (4, 5),
    "bench2": (1, 8),
    "bench3": (1, 10),
}


def run_suite(directory: Path) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
        cwd=directory,
        capture_output=True,
        text=True,
    )
    output = proc.stdout + proc.stderr
    if proc.returncode not in (0, 1):
        raise RuntimeError(f"{directory.name}: pytest did not run cleanly\n{output}")
    match = re.search(r"(\d+) failed", output)
    return (int(match.group(1)) if match else 0), output


def main() -> int:
    root = Path(__file__).resolve().parent
    ok = True
    for name, (expected, hidden) in BENCHMARKS.items():
        failed, output = run_suite(root / name)
        status = "ok" if failed == expected else "MISMATCH"
        print(f"{name}: {failed} failing tests (expected {expected}), {hidden} hidden errors: {status}")
        if failed != expected:
            ok = False
            print(output)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
