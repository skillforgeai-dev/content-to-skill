# Git Rebase Best Practices: A Team Lead's Guide

*This is a raw article that was fed to content-to-skill as input. It represents the kind of everyday content that can be transformed into a reusable skill.*

---

## Why Rebase?

Our team switched from merge-only to rebase-first about a year ago. The difference in commit history readability is night and day. Here's what we learned — the hard way.

## The Golden Rule

**Never rebase commits that have been pushed to a shared branch.** This is the one rule you cannot break. If someone else has based work on your commits, rebasing rewrites history and causes divergence nightmares.

## When to Rebase

1. **Before opening a PR** — rebase your feature branch onto the latest main. This ensures a clean, linear diff.
2. **When pulling updates** — use `git pull --rebase` instead of `git pull` to avoid unnecessary merge commits.
3. **Squashing WIP commits** — if you have 12 commits like "fix typo", "wip", "actually fix it", squash them into logical units before review.

## When NOT to Rebase

- On `main` or any shared branch — use merge commits there.
- After a PR has been reviewed — force-pushing during review makes reviewers lose track of changes. Use `--fixup` commits instead, then squash at merge time.
- When resolving complex merge conflicts — a merge commit preserves the conflict resolution history; a rebase hides it.

## Step-by-Step Workflow

### 1. Update Your Branch

```bash
git fetch origin
git rebase origin/main
```

If conflicts arise:
```bash
# Fix conflicts in your editor
git add <resolved-files>
git rebase --continue
```

If things go sideways:
```bash
git rebase --abort   # safely back to pre-rebase state
```

### 2. Interactive Rebase for Cleanup

```bash
git rebase -i HEAD~5   # last 5 commits
```

In the editor:
- `pick` — keep the commit as-is
- `squash` / `s` — merge into previous commit
- `fixup` / `f` — merge into previous, discard message
- `reword` / `r` — change commit message
- `drop` / `d` — remove the commit entirely

**Pro tip**: Order commits logically (refactors first, then features, then tests) before squashing.

### 3. Force Push Safely

After rebase, you must force push. But use the safe version:

```bash
git push --force-with-lease
```

This fails if someone else pushed to the branch since your last fetch — protecting against overwriting their work. Never use `--force` on shared branches.

### 4. Handling the "Diverged" Warning

If you see "your branch has diverged from origin/feature-x":
1. Don't panic — this is expected after a rebase
2. Verify with `git log --oneline -10` that your commits look correct
3. Then `git push --force-with-lease`

## Common Mistakes

| Mistake | Why It's Bad | Fix |
|---------|-------------|-----|
| Rebasing main | Rewrites shared history | Only rebase feature branches |
| Using `--force` | Can overwrite coworkers' commits | Always use `--force-with-lease` |
| Rebasing during review | Reviewers lose diff context | Use fixup commits instead |
| Not fetching first | Rebase onto stale main | Always `git fetch` before rebase |
| Giant squash | Loses useful granularity | Keep logical commit boundaries |

## Our Team Convention

1. All PRs must be rebased onto latest main before merge
2. Squash WIP commits but keep logical separations (e.g., "add API endpoint" + "add tests for endpoint" = 2 commits, not 1)
3. PR titles follow conventional commits: `feat:`, `fix:`, `refactor:`, `docs:`
4. Use `--force-with-lease`, never `--force`

## Automating It

We added this to `.git/hooks/pre-push`:

```bash
#!/bin/bash
protected_branch='main'
current_branch=$(git symbolic-ref HEAD | sed -e 's,.*/\(.*\),\1,')

if [ "$current_branch" = "$protected_branch" ]; then
  echo "ERROR: Direct push to $protected_branch is not allowed."
  echo "Create a feature branch and open a PR."
  exit 1
fi
```

And this alias in `.gitconfig`:

```ini
[alias]
  sync = "!git fetch origin && git rebase origin/main"
  cleanup = "rebase -i origin/main"
  safe-push = "push --force-with-lease"
```

---

*Total: ~750 words. A typical blog post or internal wiki page — exactly the kind of content teams share and forget.*
