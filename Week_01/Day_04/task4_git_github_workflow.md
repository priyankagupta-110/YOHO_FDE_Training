# Task 4: Git and GitHub Workflow

## Submission Links
- **GitHub Repository:** https://github.com
- **Merged Pull Request (#1):** https://github.com/priyankagupta-110/ai-training-week1/pull/1

## Workflow Summary
1. Created public repository `ai-training-week1` on GitHub and cloned locally.
2. Added `.gitignore` (ignoring `.env`, `__pycache__/`, `.venv/`, `*.log`) and pushed to `main`.
3. Created branch `feature/add-charts`, added `task3_matplotlib_charts.py` and `employees.csv`, pushed, and merged via Pull Request #1.
4. Created two conflicting branches (`branch-1` and `branch-2`) editing `README.md`, triggered a merge conflict in `main`, resolved it, and pushed to `origin main`.

## Commit Graph Output (`git log --oneline --graph`)
``text
*   1089dc1 (HEAD -> main, origin/main, origin/HEAD) Resolve merge conflict in README.md
|\  
| * d586243 (branch-2) Edit README on branch-2
* | 5f1c2d5 (branch-1) Edit README on branch-1
|/  
*   4d7144b Merge pull request #1 from priyankagupta-110/feature/add-charts
|\  
| * 55e2b46 (origin/feature/add-charts, feature/add-charts) Add Matplotlib chart script
|/  
* a3d8a8f Add .gitignore
* c7e6456 Initial commit
``

