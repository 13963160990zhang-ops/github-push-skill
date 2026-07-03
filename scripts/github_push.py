import subprocess
import sys
import os


def run(cmd, cwd=None):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=cwd)
    if result.returncode != 0:
        print(f"ERROR: {result.stderr.strip()}")
        sys.exit(1)
    return result.stdout.strip()


def gh_path():
    default = r"C:\Program Files\GitHub CLI\gh.exe"
    if os.path.exists(default):
        return f'"{default}"'
    return "gh"


def cmd_init(dir_path, repo_url):
    if not os.path.exists(dir_path):
        os.makedirs(dir_path, exist_ok=True)
    git_dir = os.path.join(dir_path, ".git")
    if os.path.exists(git_dir):
        print(f"Git repo already exists in {dir_path}")
    else:
        run("git init", cwd=dir_path)
        print(f"Initialized git repo in {dir_path}")
    remotes = run("git remote", cwd=dir_path)
    if "origin" in remotes:
        current_url = run("git remote get-url origin", cwd=dir_path)
        if current_url != repo_url:
            run(f"git remote set-url origin {repo_url}", cwd=dir_path)
            print(f"Updated remote origin to {repo_url}")
        else:
            print(f"Remote origin already set to {repo_url}")
    else:
        run(f"git remote add origin {repo_url}", cwd=dir_path)
        print(f"Added remote origin: {repo_url}")


def cmd_push(dir_path, message="auto commit"):
    status = run("git status --porcelain", cwd=dir_path)
    if not status:
        print("No changes to commit.")
        return
    run("git add -A", cwd=dir_path)
    run(f'git commit -m "{message}"', cwd=dir_path)
    print(f"Committed: {message}")
    branch = run("git rev-parse --abbrev-ref HEAD", cwd=dir_path)
    run(f"git push -u origin {branch}", cwd=dir_path)
    print(f"Pushed to origin/{branch}")


def cmd_create(name, public=True):
    gh = gh_path()
    visibility = "--public" if public else "--private"
    output = run(f"{gh} repo create {name} {visibility}", cwd=None)
    print(f"Created repo: {output}")


def cmd_status(dir_path):
    if os.path.exists(os.path.join(dir_path, ".git")):
        branch = run("git rev-parse --abbrev-ref HEAD", cwd=dir_path)
        status = run("git status --short", cwd=dir_path)
        remotes = run("git remote -v", cwd=dir_path)
        print(f"Branch: {branch}")
        print(f"Remotes:\n{remotes}")
        if status:
            print(f"Changes:\n{status}")
        else:
            print("Changes: (clean)")
    else:
        print(f"Not a git repo: {dir_path}")
    gh = gh_path()
    try:
        auth = run(f"{gh} auth status")
        print(f"\ngh auth: {auth}")
    except SystemExit:
        print("\ngh auth: NOT logged in")


def cmd_auth_check():
    gh = gh_path()
    try:
        output = run(f"{gh} auth status")
        print(output)
        print("\ngh CLI is authenticated and ready to use.")
    except SystemExit:
        print("gh CLI is NOT authenticated.")
        print("Please run: gh auth login --with-token")
        print("Or see references/setup.md for first-time setup guide.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python github_push.py <command> [args]")
        print("Commands: init, push, create, status, auth-check")
        sys.exit(0)
    command = sys.argv[1]
    if command == "init":
        if len(sys.argv) < 4:
            print("Usage: github_push.py init <dir> <repo_url>")
            sys.exit(1)
        cmd_init(sys.argv[2], sys.argv[3])
    elif command == "push":
        if len(sys.argv) < 3:
            print("Usage: github_push.py push <dir> [message]")
            sys.exit(1)
        msg = sys.argv[3] if len(sys.argv) > 3 else "auto commit"
        cmd_push(sys.argv[2], msg)
    elif command == "create":
        if len(sys.argv) < 3:
            print("Usage: github_push.py create <name> [public|private]")
            sys.exit(1)
        pub = sys.argv[3] != "private" if len(sys.argv) > 3 else True
        cmd_create(sys.argv[2], pub)
    elif command == "status":
        if len(sys.argv) < 3:
            print("Usage: github_push.py status <dir>")
            sys.exit(1)
        cmd_status(sys.argv[2])
    elif command == "auth-check":
        cmd_auth_check()
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
