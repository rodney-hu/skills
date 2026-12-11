# Code checks

Code has no owning skill. These are the standard checks. Add the project's own test command when it has one.

| ID | Check | Evidence |
|---|---|---|
| B1 | Build passes | build command exits 0 |
| B2 | Tests pass | test command exits 0, or "no tests" stated |
| B3 | Happy path works end to end with a real input and the real result (mock-only unit tests do not pass B3) | command or integration output showing the actual stored or returned result |
| B4 | Edge cases handled: empty input, bad input, double submit, timeout | one test or scripted call per case |
| B5 | No new console or server errors | log diff vs the last run |
| B6 | No hardcoded secrets, swallowed errors, silent data loss, or unvalidated input in changed files | reviewer reads the diff |
| B7 | Only files in scope changed | `<skill-dir>/scripts/scope_check.py` output (Loop mode) or `git diff --stat` vs the task |
| B8 | A person can verify it in under 2 minutes | copy-pasteable command or exact click steps written in the verdict |

Default sets:
- One-file fix: B1, B6, B7.
- Feature or automation: B1 to B7.
- Launch or client-facing: all, plus every design and copy check that applies.

## Evidence recipe

Before spawning the reviewer, save raw evidence only (no builder commentary) into `.eval/rounds/<n>/`:
- `build.log` (build command stdout, stderr, and exit code).
- `test.log` (test command stdout, stderr, and exit code).
- `e2e.log` (real happy-path input/output and edge-case runs).
- `scope.log` (`scope_check.py` output) and `diff.patch` (`git diff` of changed files).
