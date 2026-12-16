# Question 31 — Fork, Fix an Issue and Submit a Pull Request

## Aim
Contribute to an existing GitHub project by creating a fork, making a change that addresses a reported issue, and submitting a pull request.

## Procedure

1. Open a public repository that accepts contributions.
2. Read its contribution guidelines and select an issue that is suitable for a beginner.
3. Click **Fork** on GitHub to create your copy of the repository.
4. Clone your fork to your computer.
5. Add the original repository as the `upstream` remote.
6. Create a feature branch.
7. Make a focused change that addresses the issue.
8. Test the change, commit it and push the branch to your fork.
9. Open a pull request from your feature branch to the original repository's target branch.
10. Respond to review feedback and synchronize your fork when required.

## Commands

Replace the placeholders with the actual repository and your GitHub username.

```bash
git clone https://github.com/YOUR-USERNAME/REPOSITORY.git
cd REPOSITORY
git remote add upstream https://github.com/ORIGINAL-OWNER/REPOSITORY.git
git remote -v

git switch -c fix-issue
# Make and test the change.

git status
git add .
git commit -m "Fix issue: brief description"
git push -u origin fix-issue
```

Then open GitHub and create a pull request from `YOUR-USERNAME:fix-issue` into the original repository's target branch. Link the relevant issue in the pull-request description.

To update your local main branch from the original project:

```bash
git switch main
git fetch upstream
git merge upstream/main
git push origin main
```

Use the actual default branch name if it is not `main`. Review the changes before merging; a pull request is a proposal for review, not an automatic merge.

## Expected learning
- A **fork** is your GitHub-hosted copy of another repository.
- `origin` usually refers to your fork; `upstream` refers to the original repository.
- An **issue** tracks a bug, task or proposed improvement.
- A **pull request** proposes changes for review and integration.
- Synchronizing a fork keeps it aligned with the original repository.

## Viva questions
1. What is the difference between cloning and forking?
2. What are `origin` and `upstream`?
3. What is a GitHub issue?
4. What is a pull request?
5. Why should a contribution be tested before submitting a pull request?
6. How can a fork be synchronized with its upstream repository?
