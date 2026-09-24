"""Set up GitHub authentication using an SSH key.

This script safely checks whether an SSH key exists, creates it if missing,
prints the public key so it can be added to GitHub, and tests the SSH
connection. It avoids using shell-specific clipboard commands directly so it
works on Windows, macOS, and Linux.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys


def run_command(command: list[str]) -> int:
    """Run a command and print its output without crashing the script."""
    print(f"$ {' '.join(command)}")
    exe = shutil.which(command[0])
    if exe is None:
        print(f"Command not found: {command[0]}")
        return 1

    result = subprocess.run(command, capture_output=True, text=True)
    if result.stdout:
        print(result.stdout.strip())
    if result.stderr:
        print(result.stderr.strip())
    return result.returncode


def main() -> None:
    ssh_dir = os.path.expanduser("~/.ssh")
    os.makedirs(ssh_dir, exist_ok=True)

    key_path = os.path.join(ssh_dir, "id_ed25519")
    public_key_path = f"{key_path}.pub"

    print("GitHub SSH Authentication Setup")
    print("=" * 35)

    if not os.path.exists(key_path):
        print("Step 1: Generating an SSH key pair...")
        code = run_command([
            "ssh-keygen",
            "-t",
            "ed25519",
            "-C",
            "branhamsimiyu8289@gmail.com",
            "-f",
            key_path,
        ])
        if code != 0:
            print("SSH key generation failed. Make sure OpenSSH is installed.")
            return
    else:
        print(f"SSH key already exists at: {key_path}")

    print("\nStep 2: Copy the following public key to GitHub")
    print("GitHub -> Settings -> SSH and GPG keys -> New SSH key")
    print("-" * 35)
    if os.path.exists(public_key_path):
        with open(public_key_path, "r", encoding="utf-8") as file:
            public_key = file.read().strip()
            print(public_key)
    print("-" * 35)

    print("\nStep 3: Test GitHub SSH connection")
    print("(Run this after adding the key to GitHub)")
    result_code = run_command(["ssh", "-T", "git@github.com"])

    if result_code == 0:
        print("Authentication succeeded. GitHub SSH access is working.")
    else:
        print("Authentication is not confirmed yet.")
        print("Add the public SSH key to GitHub and run the test again.")

    print("\nDone. If GitHub says 'successfully authenticated', you're ready to use SSH remotes.")


if __name__ == "__main__":
    main()
