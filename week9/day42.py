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
        print(f"Repository check failed: {REPO_PATH}")
        print("This folder is not initialized as a Git repository.")
        print("Run: git init")
        print(f"Then run: cd \"{REPO_PATH}\"")
        raise SystemExit(1)

    result = subprocess.run(["git", "-C", REPO_PATH, *args], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Git command failed: {' '.join(args)}\n{result.stderr}")
    return result.stdout


def safe_stage_files(*filenames):
    staged = []
    for filename in filenames:
        full_path = os.path.join(REPO_PATH, filename)
        if os.path.exists(full_path):
            run_git("add", filename)
            staged.append(filename)
            print(f"Staged: {filename}")
        else:
            print(f"Skipped missing file: {filename}")
    return staged


print(f"Checking repository: {REPO_PATH}")
print("Files selected for staging:")
for file in FILES_TO_STAGE:
    print(f" - {file}")

selected = safe_stage_files(*FILES_TO_STAGE)

if not selected:
    raise SystemExit("No valid files were found to stage. Nothing was added.")

print("\nGit status preview:")
print(run_git("status", "--short"))