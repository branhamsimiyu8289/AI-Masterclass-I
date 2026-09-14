import subprocess
from pathlib import Path


def run_git_command(*args):
    subprocess.run(["git", *args], check=True)


# Replace with your GitHub-linked name and email
name = "Branham Simiyu"
email = "branhamsimiyu8289@gmail.com"

# Set your Git identity
run_git_command("config", "--global", "user.name", name)
run_git_command("config", "--global", "user.email", email)

# Set VS Code as the default editor
run_git_command("config", "--global", "core.editor", "code --wait")

# Verify the configuration
result = subprocess.run(
    ["git", "config", "--global", "--list"],
    capture_output=True,
    text=True,
    check=True,
)
print(result.stdout)


# Create a new project folder if it does not already exist
repo_dir = "smp-tracker"
repo_path = Path(__file__).resolve().parent.parent / repo_dir
repo_path.mkdir(exist_ok=True)

# Initialize Git inside the project folder
subprocess.run(["git", "init"], cwd=str(repo_path), check=True)

# Check the repository status
result = subprocess.run(
    ["git", "status"],
    cwd=str(repo_path),
    capture_output=True,
    text=True,
    check=True,
)
print(result.stdout)

# Create the .gitignore file in the repo folder
gitignore_path = repo_path / ".gitignore"
gitignore_content = """# Python
__pycache__/
*.pyc
*.pyo
.env
venv/
.venv/

# Environment variables
.env
.env.local

# Data files with sensitive content
*.csv
secrets.json

# OS files
.DS_Store
Thumbs.db

# VS Code settings
.vscode/
"""
gitignore_path.write_text(gitignore_content, encoding="utf-8")

# Create a file that should be ignored
env_file = repo_path / ".env"
env_file.write_text("SECRET_KEY=my-secret\n", encoding="utf-8")

# Check status - .env should not appear because .gitignore hides it
status = subprocess.run(
    ["git", "status", "--short"],
    cwd=str(repo_path),
    capture_output=True,
    text=True,
    check=True,
)
print(status.stdout)