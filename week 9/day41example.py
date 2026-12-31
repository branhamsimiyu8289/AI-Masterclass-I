import os
import subprocess

REPO_PATH = r"C:\Users\owenc\OneDrive\Desktop\HTML projects\kichuma-structures"
FILES_TO_STAGE = [
    "Kichuma Structures.html",
    "index.html",
    "styles.css",
    "script.js",
]


def repo_is_ready():
    if not os.path.isdir(REPO_PATH):
        return False

    result = subprocess.run(
        ["git", "-C", REPO_PATH, "rev-parse", "--is-inside-work-tree"],
        capture_output=True,
        text=True,
    )
    return result.returncode == 0 and result.stdout.strip() == "true"


def run_git(*args):
    if not repo_is_ready():
        raise RuntimeError(f"This is not a Git repo: {REPO_PATH}")

    result = subprocess.run(["git", "-C", REPO_PATH, *args], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Git command failed: {' '.join(args)}\n{result.stderr}")
    return result.stdout


def has_staged_changes():
    result = subprocess.run(
        ["git", "-C", REPO_PATH, "diff", "--cached", "--quiet"],
        capture_output=True,
        text=True,
    )
    return result.returncode == 1


def safe_add_files(*filenames):
    files_found = []
    for filename in filenames:
        full_path = os.path.join(REPO_PATH, filename)
        if os.path.exists(full_path):
            run_git("add", filename)
            files_found.append(filename)
            print(f"Staged: {filename}")
        else:
            print(f"Skipped: {filename} (file not found)")
    return files_found


print("# 1. Check current state")
print(run_git("status"))

print("\n# 2. Stage selected files")
selected = safe_add_files(*FILES_TO_STAGE)

if not selected:
    print("\nNo files were staged because none of the target files exist in this repo.")

print("\n# 3. Verify what is staged")
print(run_git("status"))

print("\n# 4. Commit")
if selected and has_staged_changes():
    print(run_git("commit", "-m", "Add website landing page and assets"))
else:
    print("Skipped commit because there are no staged changes to commit.")

print("\n# 5. Confirm clean state")
print(run_git("status"))

print("\n# 6. View history")
print(run_git("log", "--oneline", "-n", "3"))