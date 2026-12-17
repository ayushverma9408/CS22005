# Question 30 — Clone, Modify, Commit, Branch and Merge a Project

## Aim

Clone an existing project, modify a source file, record the change on a development branch, and merge it into the main branch.

## Understand the workflow

```mermaid
flowchart TD
    A[Remote repository on GitHub] -->|git clone| B[Local project copy]
    B --> C[Create development branch]
    C --> D[Edit a source file]
    D --> E[git diff: inspect changes]
    E --> F[git add and git commit]
    F --> G[Switch to main]
    G --> H[git pull: get remote updates]
    H --> I[Merge development branch]
    I --> J[Check status and history]
```

Cloning is normally the first download of a repository. Pulling is used later to bring remote changes into the current local branch.

## Procedure

1. Choose a repository you are permitted to work with.
2. Clone it to your computer.
3. Enter the project directory and inspect its files and current branch.
4. Create a development branch.
5. Modify a source file and inspect the changes.
6. Stage and commit the modification.
7. Switch to the main branch, update it from its remote if appropriate, and merge the development branch.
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

If the default branch is named `master`, use that name instead of `main`. If you do not have permission to push to the original repository, keep the work locally or use your own fork. If the project has no configured tracking branch, inspect `git remote -v` and follow the repository's contribution instructions before pulling.

## Expected learning

- `git clone` creates a local copy of a remote repository.
- `git diff` shows uncommitted changes.
- A development branch keeps a task's changes separate.
- `git pull` fetches and integrates remote updates.
- `git merge` combines branch histories.

## Common mistakes

- Forgetting to enter the cloned directory.
- Editing the main branch instead of the development branch.
- Staging the wrong path.
- Pulling without checking which branch is currently active.
- Assuming every repository uses the branch name `main`.

## Viva questions

1. What is the difference between `git clone` and `git pull`?
2. What does `git diff` display?
3. Why should work be done on a separate branch?
4. What happens when a merge conflict occurs?
5. How can you inspect commit history?
