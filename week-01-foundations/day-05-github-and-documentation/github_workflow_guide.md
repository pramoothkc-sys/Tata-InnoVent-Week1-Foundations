# Beginner Guide: Git and GitHub Workflow

## 1. Key Concepts

| Term | Simple Meaning |
|---|---|
| **Git** | A local version control tool that tracks changes to your files over time. |
| **GitHub** | An online platform that hosts Git repositories so you can back up, share, and showcase your code. |
| **Repository (Repo)** | A project folder tracked by Git, including its full commit history (stored in `.git/`). |
| **Clone** | Downloading a copy of a GitHub repository to your computer. |
| **Working Directory** | The actual files you edit on your computer. |
| **Staging Area** | The waiting area (`git add`) for changes you want to include in the next commit. |
| **Commit** | A saved snapshot of staged changes with a short message describing what changed. |
| **Remote (`origin`)** | The link pointing back to your GitHub repository URL. |
| **Push** | Uploading your local commits to GitHub (`git push`). |
| **Pull** | Downloading and merging the latest commits from GitHub (`git pull`). |

## 2. Basic Git Workflow

```text
Edit files  --->  git status  --->  git add <file>  --->  git commit -m "message"  --->  git push
```

## 3. Essential Commands Reference

```bash
# Check installed Git version
git --version

# Check configured name and email (one-time setup)
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"

# Clone an existing GitHub repository
git clone https://github.com/pramoothkc-sys/Tata-InnoVent-Week1-Foundations.git

# Enter the repository folder
cd Tata-InnoVent-Week1-Foundations

# Check remote URL
git remote -v

# Check which files were changed, added, or staged
git status

# Review exact line changes before committing
git diff

# Stage one file
git add week-01-foundations/day-03-python-fundamentals/01_variables_and_data_types.py

# Stage all changes
git add .

# Save a commit snapshot with a clear, short message
git commit -m "Add Week 1 Python exercises and documentation"

# View commit history
git log --oneline -n 10

# Push commits to the main branch on GitHub
git push origin main

# Pull latest changes from GitHub before starting new work
git pull origin main
```

## 4. Good Commit Message Tips

- Keep messages short and descriptive (around 50 characters).
- Start with an action verb: `Add`, `Update`, `Fix`, `Document`.
- Example good messages:
  - `Add Day 3 Python fundamentals programs`
  - `Add Day 4 conditional and loop exercises`
  - `Update Week 1 progress report with screenshots`
- Avoid vague messages like `changes`, `final`, or `update`.

## 5. Never Commit Unnecessary Files

Use a `.gitignore` file to keep temporary files out of GitHub, such as:
- `__pycache__/` and `*.pyc`
- Virtual environments (`.venv/`, `venv/`)
- Editor settings (`.vscode/`)
- Passwords, API keys, or personal secrets
