# Lab 12 — Git and GitHub Version Control

This final practical group covers Questions 29–31 from the compiled Python Programming Experiments sheet. These are Git/GitHub workflow exercises, so they are documented as practical procedures rather than Python scripts.

## The big picture

Git records changes to files over time. GitHub hosts Git repositories online and adds collaboration features such as issues and pull requests.

```mermaid
flowchart TD
    A[Create or clone a repository] --> B[Edit project files]
    B --> C[git status and git diff]
    C --> D[git add: stage changes]
    D --> E[git commit: save a snapshot]
    E --> F{Need separate work?}
    F -->|Yes| G[Create a branch]
    G --> H[Make and commit changes]
    H --> I[Merge branch]
    F -->|No| J[Continue on current branch]
    I --> K[Review project history]
    J --> K
```

## Question index

| Question | Practical | Guide |
|---|---|---|
| 29 | Create a Git repository; commit, create a branch and merge | [29-git-basics.md](29-git-basics.md) |
| 30 | Clone a project, modify a file, commit on a development branch and merge | [30-clone-branch-merge.md](30-clone-branch-merge.md) |
| 31 | Fork a repository, resolve an issue, submit a pull request and synchronize | [31-fork-issue-pull-request.md](31-fork-issue-pull-request.md) |

## Git vocabulary at a glance

| Term | Meaning |
|---|---|
| Repository | Project folder whose history Git tracks |
| Working directory | Current files you are editing |
| Staging area | Selected changes prepared for the next commit |
| Commit | A saved snapshot in the repository history |
| Branch | A separate line of development |
| Merge | Combines changes from another branch |
| Clone | Downloads a repository and its history to your computer |
| Fork | Creates your own GitHub-hosted copy of another repository |
| Remote | A named link to a repository hosted elsewhere |
| Pull request | A proposal to review and integrate changes |

## Tools required

- Git installed on the computer.
- A terminal or command prompt.
- A GitHub account for the fork and pull-request exercise.
- A text editor or IDE.

## Basic verification commands

```bash
git --version
git status
git branch
git remote -v
git log --oneline --graph --all
```

## Important

Use a practice repository or a project you are authorized to modify. Read contribution guidelines before opening a pull request. The commands in these guides are examples; replace repository URLs, branch names and file paths with the values for your chosen project. Git installations may use `main` or `master` as the initial branch name; check with `git branch`.

## Viva preparation

1. What problem does version control solve?
2. Differentiate Git and GitHub.
3. Explain working directory, staging area and repository.
4. Differentiate commit, branch and merge.
5. Differentiate clone, fork and pull.
6. What are origin and upstream remotes?
7. What is a merge conflict?
8. Explain the purpose of a pull request.

## Visual note

The diagrams in this lab are embedded as Mermaid code. GitHub renders Mermaid blocks directly in Markdown files, so they remain editable alongside the notes.
