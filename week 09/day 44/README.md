# Day 44 — GitHub SSH Setup

File: `day44.py`

Checks for `~/.ssh/id_ed25519` (generating one with `ssh-keygen` if missing), displays the public key to copy into GitHub, and tests authentication with `ssh -T git@github.com`.

## Sample Output
```text
GitHub SSH Authentication Setup
===================================
SSH key already exists at: C:\Users\<user>\.ssh\id_ed25519

Step 2: Copy the following public key to GitHub
GitHub -> Settings -> SSH and GPG keys -> New SSH key
...
Done. If GitHub says 'successfully authenticated', you're ready to use SSH remotes.
```
