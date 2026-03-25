# Git Version Control - Complete Guide for Beginners

## What is Git?

Git is like a **time machine** for your code. It records every change you make so you can:
- ✓ See who changed what
- ✓ Undo mistakes
- ✓ Work with teams
- ✓ Track project history

---

## Git Workflow (Simple View)

```
Your Files
    ↓
Stage Files (git add)
    ↓
Commit (git commit) → Saved with message
    ↓
Push to GitHub (git push) → Send to cloud backup
```

---

## Key Concepts Explained

### 1. **Repository** (Repo)
- Folder where Git tracks changes
- Contains hidden `.git` folder with history

### 2. **Staging Area** (Index)
- Temporary holding area
- You add files here before committing

### 3. **Commit**
- Snapshot of your code at a point in time
- Has unique ID + message
- Example: "Fix data cleaning bug"

### 4. **Branch**
- Separate version of your code
- Like parallel universes
- `main` = official version
- `feature` = test new ideas safely

### 5. **Push**
- Upload commits to GitHub (cloud)
- Backup + share with team

### 6. **Pull**
- Download latest code from GitHub
- Keep your local copy updated

---

## Git States

```
✓ UNTRACKED      ← New file, Git doesn't know
  (git add)
    ↓
✓ STAGED         ← Ready to commit
  (git commit)
    ↓
✓ COMMITTED      ← Saved in history
  (git push)
    ↓
✓ PUSHED         ← On GitHub (cloud)
```

---

## Basic Commands You NEED

### 1. Initialize Git
```bash
git init
```
- Creates `.git` folder in your project
- Starts tracking changes
- **Run once per project**

### 2. Check Status
```bash
git status
```
- Shows files changed
- Shows staged files
- Shows commits ahead

### 3. Add Files (to staging)
```bash
git add filename.py           # Add one file
git add .                     # Add ALL files
git add *.py                  # Add all Python files
```
- Prepares files for commit
- Like putting items in a cart before paying

### 4. Commit (Save)
```bash
git commit -m "Clear message about what changed"
```
- Saves snapshot with message
- Message = **description of changes**
- **Never commit without message!**

### 5. View History
```bash
git log
```
- Shows all commits
- Who, when, message

### 6. See Differences
```bash
git diff                      # Unsaved changes
git diff filename.py          # Changes in one file
```

---

## Git Workflow Example

### Step 1: Start Fresh
```bash
git init
git status
```

### Step 2: Create/Modify Files
```
(You edit pipeline/extract.py)
```

### Step 3: Check What Changed
```bash
git status   # Shows modified files
git diff     # Shows exact changes
```

### Step 4: Stage Changes
```bash
git add pipeline/extract.py
# or
git add .                    # Stage everything
```

### Step 5: Commit
```bash
git commit -m "Fix bug in extract function"
```

### Step 6: Verify
```bash
git log      # See your commit
git status   # Should say "nothing to commit"
```

---

## Good Commit Messages

### ✓ GOOD
- "Add unit tests for transform function"
- "Fix missing value handling in cleaner"
- "Update database schema"
- "Add logging to pipeline"

### ✗ BAD
- "fix"
- "stuff"
- "asdf"
- "updates"

**Why?** Future you (and your team) needs to understand what changed!

---

## Git Commands Cheat Sheet

| Command | What It Does |
|---------|------------|
| `git init` | Start tracking project |
| `git status` | See what changed |
| `git add .` | Stage all changes |
| `git commit -m "msg"` | Save with message |
| `git log` | See commit history |
| `git diff` | See changes |
| `git branch` | List branches |
| `git checkout -b name` | Create new branch |
| `git push` | Upload to GitHub |
| `git pull` | Download from GitHub |

---

## .gitignore File

Files/folders to **NOT** track:

```
venv/              # Virtual environment
__pycache__/       # Python cache
*.pyc              # Compiled Python
.env               # Passwords/secrets
database/          # Local database
data/raw/          # Raw data (too big)
```

Create `.gitignore` in project root.

---

## GitHub Setup (Optional but Recommended)

1. Create GitHub account
2. Create new repo on GitHub
3. Connect local repo to GitHub
4. Push code

Commands:
```bash
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
git branch -M main
git push -u origin main
```

---

## Next: Let's Practice!

You'll:
1. Initialize Git in your project
2. Stage all files
3. Make first commit
4. View commit history

Ready?
