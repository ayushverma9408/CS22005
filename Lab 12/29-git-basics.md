# Question 29 — Create a Git Repository and Practise Version Control

## Aim
Create a local Git repository and practise staging, committing, branching and merging.

## Procedure

1. Create a folder for a small practice project and open a terminal inside it.
2. Initialize Git.
3. Create a sample file, then check the repository status.
4. Stage the file and create the first commit.
5. Create and switch to a feature branch.
6. Make a change on that branch and commit it.
7. Switch back to the main branch and merge the feature branch.

## Commands

```bash
mkdir git-practice
cd git-practice
git init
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

If your initial branch is named `master`, use `git switch master` instead of `git switch main`.

## Expected learning
- Git tracks snapshots of project files.
- `git add` stages changes; `git commit` records them.
- A branch provides an independent line of development.
- Merging brings another branch's changes into the current branch.

## Viva questions
1. What is version control?
2. Differentiate Git and GitHub.
3. What is the staging area?
4. What is a commit?
5. Why do developers use branches?
6. What is a merge conflict?
