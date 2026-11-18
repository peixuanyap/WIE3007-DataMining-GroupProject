# Team Workflow Guide

Please read this once before you start. Our marks for "GitHub contributions"
depend on everyone following it.

## Requirements from the project brief (each member)

- [ ] At least **6 commits** between Weeks 5–13, spread out (not all in one day)
- [ ] Work only on **your own branch**
- [ ] **Meaningful commit messages**
- [ ] Contribute to at least **one notebook section** and **one model**
- [ ] **Review or comment on at least one pull request**

The team leader checks commit logs every two weeks (`docs/contribution_tracker.md`).

## One-time setup (10 minutes)

1. **Accept the GitHub invite** (check your email or github.com/notifications).
2. **Create a personal access token** so Colab can push to the repo:
   GitHub → Settings → Developer settings → Personal access tokens →
   **Tokens (classic)** → Generate new token → tick **`repo`** →
   expiry: after the semester ends → Generate. Copy it.
3. **Add the token to Colab**: open any Colab notebook → 🔑 icon on the left
   (Secrets) → Add new secret → Name: `GITHUB_TOKEN`, Value: your token →
   turn on **Notebook access**.
4. **Connect Colab to GitHub**: in Colab, File → Open notebook → **GitHub**
   tab → tick **Include private repos** → authorise.

> Never paste a token or API key directly into a notebook cell. Always use
> Colab Secrets. Anything in a cell gets committed to GitHub.

## Daily workflow

1. **Open your notebook from GitHub**: Colab → File → Open notebook → GitHub
   tab → choose our repo → choose **your branch** → open your notebook.
2. **Run the first cell (SETUP)**. Fill in your branch, name and the email
   linked to your GitHub account once. It clones the repo, switches to your
   branch and pulls the latest shared files from `main`.
3. **Do your work.**
4. **Run the last cell (SAVE OUTPUTS)**. It commits and pushes your
   generated files (metrics, figures, models, data) to your branch.
5. **Save the notebook itself**: File → **Save a copy in GitHub** →
   Repository: ours → Branch: **your branch** → File path: keep the same path
   (e.g. `notebooks/06_model_random_forest.ipynb`) → write a commit message → OK.
6. When a piece of work is finished, **open a pull request** on GitHub:
   Pull requests → New → base: `main` ← compare: `your-branch` → fill in the
   template → request a review from the next member (see below).

## Commit messages

Say *what* changed and *why*, in the imperative:

| ✅ Good | ❌ Bad |
|---|---|
| `Add Random Forest with GridSearchCV tuning` | `update` |
| `Fix data leakage: fit scaler on train only` | `fix` |
| `Add sentiment features using FinBERT` | `Created using Colab` |

Colab's default message is "Created using Colab". Always replace it.

## Pull request review rotation

| Author | Reviewer |
|---|---|
| Leader | Member 2 |
| Member 2 | Member 3 |
| Member 3 | Member 4 |
| Member 4 | Member 5 |
| Member 5 | Leader |

A review is a real comment, e.g. "Checked metrics match `results/metrics/` ✔"
or "Should `max_depth` also be tuned?". Approving with no comment doesn't count.

## Rules that keep the project working

- **Only edit your own notebooks.** Two people editing the same `.ipynb`
  always causes merge conflicts.
- **Always use `load_split()` and `evaluate()` from `src/utils.py`.** Never make
  your own train/test split.
- Changes to `src/utils.py` go through a PR and the leader must approve.
- Use `random_state=42` everywhere.
- Log every GenAI / LLM use in `docs/ai_usage_log.md` (tool, purpose, prompt).
- Merge conflict or stuck? Message the group before forcing anything.
  **Never `git push --force`.**
