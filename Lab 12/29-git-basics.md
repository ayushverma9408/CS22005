# Question 29 — Create a Git Repository and Practise Version Control

## Aim

Create a local Git repository and practise staging, committing, branching and merging.

## Understand the workflow

```mermaid
flowchart TD
    A[Create project folder] --> B[git init]
    B --> C[Create notes.txt]
    C --> D[git status]
    D --> E[git add notes.txt]
    E --> F[git commit]
    F --> G[Create feature branch]
    G --> H[Edit and commit change]
    H --> I[Switch to main]
    I --> J[Merge feature branch]
    J --> K[Inspect git log]
```

Think of the staging area as a preparation tray: `git add` selects which changes will enter the next commit. A commit then records those staged changes in the repository history.

## Procedure

1. Create a folder for a small practice project and open a terminal inside it.
2. Initialize Git.
3. Rename the initial branch to `main` so the later commands use a known branch name.
4. Create a sample file, then check the repository status.
5. Stage the file and create the first commit.
6. Create and switch to a feature branch.
7. Make a change on that branch and commit it.
8. Switch back to the main branch and merge the feature branch.

## Commands

```bash
mkdir git-practice
cd git-practice
git init
git branch -M main
echo "First version" > notes.txt
git status
git add notes.txt
git commit -m "Add initial notes"

git switch -c feature-update
echo "Added on feature branch" >> notes.txt
git add notes.txt
git commit -m "Update notes on feature branch"

git switch main
git merge feature-update
git log --oneline --graph --all
```

If your Git version does not support `git switch`, the older equivalent is `git checkout`. The `git branch -M main` command makes the initial branch name consistent for this exercise.

If Git asks you to identify yourself before the first commit, configure a display name and an email address for your commits:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Use an email address you are comfortable associating with your Git commits. You can omit `--global` to configure identity only for this repository.

## Expected learning

- Git tracks snapshots of project files.
- `git add` stages changes; `git commit` records them.
- A branch provides an independent line of development.
- Merging brings another branch's changes into the current branch.
- `git log --oneline --graph --all` helps visualize repository history.

## Common mistakes

- Running Git commands outside the project folder.
- Forgetting to stage a modified file before committing.
- Trying to switch to `main` when the initial branch has another name.
- Editing the same lines differently on two branches and then needing to resolve a merge conflict.

## Viva questions

1. What is version control?
2. Differentiate Git and GitHub.
3. What is the staging area?
4. What is a commit?
5. Why do developers use branches?
6. What is a merge conflict?
