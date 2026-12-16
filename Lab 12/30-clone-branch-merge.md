# Question 30 — Clone, Modify, Commit, Branch and Merge a Project

## Aim
Clone an existing project, modify a source file, record the change on a development branch, and merge it into the main branch.

## Procedure

1. Choose a repository you are permitted to work with.
2. Clone it to your computer.
3. Enter the project directory and inspect its files and current branch.
4. Create a development branch.
5. Modify a source file and inspect the changes.
6. Stage and commit the modification.
7. Switch to the main branch and merge the development branch.
8. Verify the resulting history and working-tree status.

## Commands

Replace the URL with the repository you have chosen.

```bash
git clone https://github.com/OWNER/REPOSITORY.git
cd REPOSITORY
git status
git branch

git switch -c development
# Edit an existing source file using your editor.

git diff
git add path/to/modified-file
git commit -m "Update source file"

git switch main
git pull
git merge development
git log --oneline --graph --all
git status
```

If the default branch is named `master`, use that name instead of `main`. If you do not have permission to push to the original repository, keep the work locally or use your own fork.

## Expected learning
- `git clone` creates a local copy of a remote repository.
- `git diff` shows uncommitted changes.
- A development branch keeps a task's changes separate.
- `git pull` fetches and integrates remote updates.
- `git merge` combines branch histories.

## Viva questions
1. What is the difference between `git clone` and `git pull`?
2. What does `git diff` display?
3. Why should work be done on a separate branch?
4. What happens when a merge conflict occurs?
5. How can you inspect commit history?
