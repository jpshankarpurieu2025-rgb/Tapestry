# Push to GitHub (one-time auth fix)

Your code is **committed locally** on branch `main`. Push failed because Git used the account **Arthavruksha**, not **jpshankarpurieu2025-rgb**.

## Option A — GitHub CLI (easiest)

```bash
cd "/Users/jayshankarpure/PP Final Project"
gh auth login
# choose GitHub.com, HTTPS, login as jpshankarpurieu2025-rgb
gh repo sync  # or:
git push -u origin main
```

## Option B — SSH (if you use SSH keys on the jpshankarpur… account)

```bash
cd "/Users/jayshankarpure/PP Final Project"
git remote set-url origin git@github.com:jpshankarpurieu2025-rgb/Tapestry.git
git push -u origin main
```

## Option C — HTTPS with personal access token

1. GitHub → Settings → Developer settings → Fine-grained or classic **token** with `repo` scope for `Tapestry`.
2. Push when prompted, username `jpshankarpurieu2025-rgb`, password = **the token**.

```bash
cd "/Users/jayshankarpure/PP Final Project"
git push -u origin main
```

---

Remote is already set to: `https://github.com/jpshankarpurieu2025-rgb/Tapestry.git`

After a successful push, the empty repo will show all files at:  
https://github.com/jpshankarpurieu2025-rgb/Tapestry
