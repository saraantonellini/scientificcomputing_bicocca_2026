# Lecture 6 – Git exercises

All the work for these exercises is in the git history of this repository.
---

## Q1: Time machine

 Pick (or write) a tiny Python script, perhaps one that evaluates a mathematical function.

 - Commit the original version.
 - Modify the function and commit again.
 - Introduce another change. Commit.
 - Inspect the differences between commits (Hint: `git diff`)
 - Retrieve the original version of a file without deleting the subsequent commits (Hint: `git checkout`)

Script: `q1_time_machine/function.py`, which evaluates a function f(x) for x = 0, ..., 4.

**Commit the original version, f(x) = x²**

```bash
git add working/L06_git/q1_time_machine/function.py
```
Save this version in the history:
```bash
git commit -m "Q1: original version"
```

**Modify the function, f(x) = x² + 1, and commit again**

After editing the file, save the new version:
```bash
git commit -am "Q1: modify the function"
```

**Another change, f(x) = x³ + 1, and commit**

```bash
git commit -am "Q1: another change"
```

**Inspect the differences between commits**

List the commits of this file, each with its short code (hash):
```bash
git log --oneline -- working/L06_git/q1_time_machine/function.py
```
Show what changed between the original version and the last one:
```bash
git diff <hash_original> <hash_another_change> -- working/L06_git/q1_time_machine/function.py
```

**Retrieve the original version without deleting the later commits**

Bring back the file as it was in the original commit:
```bash
git checkout <hash_original> -- working/L06_git/q1_time_machine/function.py
```
Save it as a new commit:
```bash
git commit -m "Q1: restore the original version"
```

---

## Q2: Parallel universes

 Students start from a repository with a Python plotting script.

 - Create a branch called `new-plot`.
 - Change the plotting script to, say, add a plot title *in that branch*.
 - Switch back to the `main` branch and change the axis labels.
 - Merge `new-plot` into `main`.
 - Verify that both changes are present.

Script: `q2_parallel_universes/plot.py`, which plots sin(x).

**Commit the starting script on `main`**

```bash
git add working/L06_git/q2_parallel_universes/plot.py
git commit -m "Q2: original plotting script"
```

**Create the branch `new-plot`**

Create the new branch and move to it:
```bash
git checkout -b new-plot
```

**Add a plot title in `new-plot`**

After adding `ax.set_title("Sine function")` to the script, save it in this branch:
```bash
git commit -am "Q2: add plot title (new-plot branch)"
```

**Go back to `main` and change the axis labels**

Move back to `main`:
```bash
git checkout main
```
After changing the axis labels, save it in `main`:
```bash
git commit -am "Q2: change axis labels (main branch)"
```

**Merge `new-plot` into `main`**

Bring the changes of `new-plot` into `main`:
```bash
git merge new-plot -m "Q2: merge new-plot into main"
```
Running the script now gives a plot with both the title and the new axis labels.

---

## Upload to GitHub

Send `main` and the branch `new-plot` to my fork on GitHub:
```bash
git push origin main
git push origin new-plot
```