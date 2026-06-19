# Useful Git Tips

A collection of handy Git commands and workflows for everyday development.

## Undoing Changes

### Undo the last commit (keep changes staged)
```bash
git reset --soft HEAD~1
```

### Discard all uncommitted changes
```bash
git checkout -- .
```

### Amend the last commit message
```bash
git commit --amend -m "New commit message"
```

## Branching

### Create and switch to a new branch
```bash
git checkout -b feature/my-new-feature
```

### Delete a local branch
```bash
git branch -d branch-name
```

### List all branches (local and remote)
```bash
git branch -a
```

## Stashing

### Stash current changes
```bash
git stash
```

### Apply the most recent stash
```bash
git stash pop
```

### List all stashes
```bash
git stash list
```

## Viewing History

### Show a compact log
```bash
git log --oneline --graph --all
```

### See what changed in a specific commit
```bash
git show <commit-hash>
```

### Find who last modified each line of a file
```bash
git blame filename.txt
```

## Collaboration

### Fetch and prune deleted remote branches
```bash
git fetch --prune
```

### Rebase your branch on top of main
```bash
git rebase main
```

### Cherry-pick a commit from another branch
```bash
git cherry-pick <commit-hash>
```

---

*Happy coding!*
