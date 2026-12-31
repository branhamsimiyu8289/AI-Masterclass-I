# Day 41 — Git Setup & `.gitignore`

Files: `day41.py`, `day41example.py`

Automating `git config`, `git init`, `.gitignore` creation, and safe staging/committing via `subprocess`. *(Note: `day41.py` sets global Git config and uses `Path(__file__).parent.parent / "smp-tracker"`; `day41example.py` targets a hardcoded local repo path.)*

## Sample Output
```text
# 1. Check current state
On branch master
...
# 2. Stage selected files
Staged: index.html
Staged: styles.css
Staged: script.js
```
*(Actual output depends on your local Git config and target repository.)*
