# Contributing

This guide explains how to work on this repository. Everything in the
repository (code, comments, docs, commits, branch names, Pull Requests) must be
written in **English**.

## 1. Clone the repository (once)

```powershell
git clone https://github.com/<OWNER_USERNAME>/search-benchmark.git
cd search-benchmark
```

Then set up Python:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## 2. Create or switch to your branch

Each student works on one personal branch. Never commit directly to `main`.

| Student | Branches |
|---------|----------|
| Joel    | `feature/joel-sorting`, later `feature/joel-integration` |
| David   | `feature/david-sequential`, `feature/david-results-table` |
| Derlis  | `feature/derlis-binary`, `feature/derlis-integration-tests` |
| Juan    | `feature/juan-benchmark` |

If the branch already exists on GitHub:

```powershell
git fetch origin
git switch feature/<your-branch>
```

If you need to create it yourself:

```powershell
git switch main
git pull origin main
git switch -c feature/<your-branch>
```

## 3. Work only on your files

See the ownership table in [docs/team-workflow.md](docs/team-workflow.md).
Do not edit files owned by another student. If you need a change there, open an
Issue or ask the owner.

## 4. Check your changes

```powershell
git status
git diff
python -m unittest discover -s tests -v
```

## 5. Commit

Make small commits with a clear English message using this format:

```text
<type>: <short description in imperative mood>
```

Types: `feat`, `fix`, `test`, `docs`, `chore`, `refactor`.

Examples:

```text
chore: initialize project boilerplate
feat: implement sequential search
feat: implement binary search
test: add dataset validation tests
docs: document benchmark methodology
fix: correct comparison counting
```

```powershell
git add <file-1> <file-2>
git commit -m "feat: implement sequential search"
```

## 6. Push your branch

```powershell
git push -u origin feature/<your-branch>
```

After the first push, `git push` is enough.

## 7. Open a Pull Request

1. Open the repository on GitHub.
2. Click **Compare & pull request** for your branch.
3. Base branch: `main`. Compare branch: your branch.
4. Write an English title and description: what changed, how to test it.
5. Click **Create pull request**.

## 8. Request a review

In the Pull Request, open **Reviewers** and select the repository owner. The
`CODEOWNERS` file also requests the owner's review automatically.

## 9. Merge

- A Pull Request can be merged only after the required approval and passing
  checks.
- The author must not merge without approval.
- After the merge, update your local copy:

```powershell
git switch main
git pull origin main
```

To continue working, bring `main` into your branch:

```powershell
git switch feature/<your-branch>
git merge main
```
- Pull Requests are merged with **Squash and merge**: all commits of a PR
  become one commit in `main`, and the PR title becomes the commit message.
- Do not delete your branch after the merge. Branches are part of the project
  evidence.
- If you keep working on the same branch after a merge, first run
  `git fetch origin` and `git merge origin/main`.