# Git Best Practices

A quick reference guide for keeping your Git workflow clean and collaborative.

## Commit Messages

- Use the imperative mood: "Add feature" not "Added feature"
- Keep the subject line under 50 characters
- Separate subject from body with a blank line
- Use the body to explain *what* and *why*, not *how*

## Branching Strategy

| Branch | Purpose |
|--------|---------|
| `main` | Production-ready code |
| `develop` | Integration branch for features |
| `feature/*` | New features in progress |
| `fix/*` | Bug fixes |
| `release/*` | Release preparation |

## Tips

1. **Commit often** — Small, focused commits are easier to review and revert.
2. **Pull before you push** — Avoid merge conflicts by staying up to date.
3. **Use `.gitignore`** — Keep generated files and secrets out of version control.
4. **Review diffs before committing** — A quick `git diff --staged` catches mistakes early.
5. **Tag releases** — Use semantic versioning (e.g., `v1.2.0`) for clarity.

## Useful Commands

```bash
# Undo the last commit but keep changes staged
git reset --soft HEAD~1

# See a compact log
git log --oneline --graph --all

# Stash changes temporarily
git stash push -m "work in progress"

# Interactive rebase for cleaning up history
git rebase -i HEAD~3
```

## Resources

- [Pro Git Book](https://git-scm.com/book/en/v2)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Git Flight Rules](https://github.com/k88hudson/git-flight-rules)
