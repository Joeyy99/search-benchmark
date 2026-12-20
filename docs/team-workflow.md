# Team Workflow

## File ownership

Each file has one owner so students do not edit the same lines.

| Owner | Files |
|-------|-------|
| Joel | `README.md`, `CONTRIBUTING.md`, `CODEOWNERS`, `pyproject.toml`, `requirements.txt`, `.gitignore`, `data/`, `docs/project-overview.md`, `docs/team-workflow.md`, `src/search_benchmark/main.py`, `src/search_benchmark/datasets/`, `src/search_benchmark/algorithms/search_result.py`, `tests/test_datasets.py`, `tests/test_search_result.py` |
| David | `src/search_benchmark/algorithms/sequential_search.py`, `tests/test_sequential_search.py` |
| Derlis | `src/search_benchmark/algorithms/sorting.py`, `src/search_benchmark/algorithms/binary_search.py`, `tests/test_sorting.py`, `tests/test_binary_search.py` |
| Juan | `src/search_benchmark/benchmark/`, `src/search_benchmark/reporting/`, `docs/benchmark-methodology.md`, `docs/evidence/`, new `tests/test_runner.py` and `tests/test_results_table.py` |
| Shared | `docs/algorithms.md`: each student edits only the section about their own algorithm |

## Branches

| Student | Branch |
|---------|--------|
| Joel | `feature/joel-boilerplate` |
| David | `feature/david-sequential` |
| Derlis | `feature/derlis-binary` |
| Juan | `feature/juan-benchmark` |

## Review rules

- Nobody pushes directly to `main`.
- Every change enters `main` through a Pull Request.
- Joel reviews and approves the Pull Requests of David, Derlis and Juan.
- GitHub does not allow approving your own Pull Request. Joel's own Pull
  Requests are merged using the administrator bypass (see below).
- Pull Requests use **Squash and merge** only (configured in the `main` ruleset).
## GitHub configuration (done by Joel)

`CODEOWNERS` only requests a review. The rules are enforced by a branch
protection rule (or a repository ruleset) on `main`:

- Require a pull request before merging.
- Require at least 1 approval.
- Require review from Code Owners.
- Block force pushes.
- Block branch deletion.
- Allow the administrator to bypass: in a classic branch protection rule keep
  **Do not allow bypassing the above settings** UNCHECKED; in a ruleset add
  the **Repository admin** role to the bypass list with mode
  **Pull requests only**.

With this configuration the three collaborators cannot merge without Joel's
approval, while Joel (the administrator) can merge his own Pull Request.
