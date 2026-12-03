# Team workflow

How the four of us worked on one codebase without overwriting each other's work.

## Rules
1. **One owner per file.** Each person edited only the files they were responsible for. `clean_data.py` and `data/` were changed by one person only, so every result comes from the same cleaned table.
2. **Pull before you work, push when something works.** Everyone started each session by pulling the latest version from GitHub.
3. **Check before merging.** A notebook was only merged after `python check_ready.py <notebook>` reported 🟢 READY TO MERGE (it re-runs the notebook from scratch and checks its key results).
4. **Changes from teammates came in as pull requests**, reviewed before merging into `main`.

## Setting up a copy
Requires Python 3.10+ and Git.

```bash
git clone https://github.com/dx5me/rentgap-bc.git
cd rentgap-bc
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt ipykernel
python test_clean_data.py        # expect 7 passing tests
```

In VS Code, select the `.venv` interpreter (**Python: Select Interpreter**) and the `.venv` kernel for the notebooks.

## Checking a notebook before merging

```bash
python check_ready.py task1.ipynb
python check_ready.py task2.ipynb
python check_ready.py housing.ipynb
```

The checker fails if any cell crashes, a key value is wrong (for example `len(high)` must be 18), a chart file is missing, or a written answer still contains `___` blanks. The variable names `high`, `underserved` and `groups` are checked, so they should not be renamed.

## Note for macOS users
Keep the `.venv` folder out of iCloud-synced folders (or mark the project folder **Keep Downloaded** in Finder). If iCloud offloads the installed packages, Python stalls when importing them.
