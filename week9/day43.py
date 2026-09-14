"""Demonstrate a Git branch workflow using real git commands in a temporary repo.

This script creates a temporary repository, runs the branch commands, and prints
all output so you can see the real workflow in action without modifying your
main project.
"""

from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path


def run_command(command, cwd: Path, *, shell: bool = False) -> str:
    """Execute a command and return the captured stdout/stderr."""
    result = subprocess.run(
        command,
        cwd=cwd,
        text=True,
        capture_output=True,
        check=False,
        shell=shell,
    )
    output = (result.stdout + result.stderr).strip()
    if result.returncode != 0 and output:
        print(output)
    return output


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="git-branch-demo-") as tmp_dir:
        repo_dir = Path(tmp_dir)

        print("Creating a temporary Git repository...")
        run_command(["git", "init", "-b", "main"], repo_dir)
        run_command(["git", "config", "user.name", "Demo User"], repo_dir)
        run_command(["git", "config", "user.email", "demo@example.com"], repo_dir)

        (repo_dir / "README.md").write_text("# Demo project\n", encoding="utf-8")
        (repo_dir / "tracker.py").write_text("print('tracker ready')\n", encoding="utf-8")
        (repo_dir / ".gitignore").write_text("__pycache__/\n", encoding="utf-8")
        run_command(["git", "add", "README.md", "tracker.py", ".gitignore"], repo_dir)
        run_command(["git", "commit", "-m", "Initial project setup"], repo_dir)

        print("\n1. See all branches:")
        print("   git branch")
        print(run_command(["git", "branch"], repo_dir))

        print("\n2. Create a new branch:")
        print("   git branch feature/api-dashboard")
        print(run_command(["git", "branch", "feature/api-dashboard"], repo_dir))

        print("\n3. Switch to that branch:")
        print("   git switch feature/api-dashboard")
        print(run_command(["git", "switch", "feature/api-dashboard"], repo_dir))

        print("\n4. Create and switch to a new branch in one step:")
        print("   git switch -c feature/coaching-module")
        print(run_command(["git", "switch", "-c", "feature/coaching-module"], repo_dir))

        print("\n5. Confirm current branch:")
        print("   git branch")
        print(run_command(["git", "branch"], repo_dir))

        print("\n6. Return to main branch:")
        print("   git switch main")
        print(run_command(["git", "switch", "main"], repo_dir))

        print("\n7. Start on main, create feature branch:")
        branch_exists = "feature/coaching-module" in run_command(["git", "branch", "--list"], repo_dir)
        if branch_exists:
            print("   Branch already exists; switching to it instead.")
            print(run_command(["git", "switch", "feature/coaching-module"], repo_dir))
        else:
            print("   git switch -c feature/coaching-module")
            print(run_command(["git", "switch", "-c", "feature/coaching-module"], repo_dir))

        print("\n8. Create a new file on this branch:")
        print("   touch coaching.py")
        coaching_file = repo_dir / "coaching.py"
        coaching_file.write_text("def get_coaching(sleep, water, steps):\n    return {'sleep': sleep, 'water': water, 'steps': steps}\n", encoding="utf-8")
        print("   echo \"def get_coaching(sleep, water, steps): pass\" > coaching.py")

        print("\n9. Stage and commit on the feature branch:")
        print("   git add coaching.py")
        print(run_command(["git", "add", "coaching.py"], repo_dir))
        print("   git commit -m \"Add coaching module skeleton\"")
        print(run_command(["git", "commit", "-m", "Add coaching module skeleton"], repo_dir))

        print("\n10. Switch back to main:")
        print("   git switch main")
        print(run_command(["git", "switch", "main"], repo_dir))

        print("\n11. Verify coaching.py is not on main:")
        print("   dir")
        print(run_command("dir", repo_dir, shell=True))

        print("\n12. Switch back to the feature branch:")
        print("   git switch feature/coaching-module")
        print(run_command(["git", "switch", "feature/coaching-module"], repo_dir))
        print("   dir")
        print(run_command("dir", repo_dir, shell=True))

        print("\nWorkflow complete.")


if __name__ == "__main__":
    main()

#setting up GitHub authentication
