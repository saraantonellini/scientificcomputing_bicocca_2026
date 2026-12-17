# Lecture 6 – Git exercises

All the work for these exercises is recorded in the git history of this repository.

## Q1: Time machine

> Pick (or write) a tiny Python script, perhaps one that evaluates a mathematical function.
>
> - Commit the original version.
> - Modify the function and commit again.
> - Introduce another change. Commit.
> - Inspect the differences between commits (Hint: `git diff`)
> - Retrieve the original version of a file without deleting the subsequent commits (Hint: `git checkout`)

Script: `q1_time_machine/function.py`, which evaluates a function f(x) for x = 0, ..., 4.

| Commit message | f(x) |
|---|---|
| `Q1: original version` | x² |
| `Q1: modify the function` | x² + 1 |
| `Q1: another change` | x³ + 1 |
| `Q1: restore the original version` | x² |

Differences between commits:

```bash
git log --oneline -- working/L06_git/q1_time_machine/function.py
git diff <hash_original> <hash_another_change> -- working/L06_git/q1_time_machine/function.py
```

Retrieve the original version without deleting the later commits:

```bash
git checkout <hash_original> -- working/L06_git/q1_time_machine/function.py
git commit -m "Q1: restore the original version"
```

`git checkout <hash> -- <file>` only brings back the content of that file as it was in the original commit; the history is not touched, so all the intermediate commits are still in `git log`.

---

## Q2: Parallel universes

> Students start from a repository with a Python plotting script.
>
> - Create a branch called `new-plot`.
> - Change the plotting script to, say, add a plot title *in that branch*.
> - Switch back to the `main` branch and change the axis labels.
> - Merge `new-plot` into `main`.
> - Verify that both changes are present.

Script: `q2_parallel_universes/plot.py`, which plots sin(x).

```bash
git checkout -b new-plot          # create the branch and switch to it
# add ax.set_title("Sine function")
git commit -am "Q2: add plot title (new-plot branch)"
git push -u origin new-plot

git checkout main                 # back to main
# change the axis labels
git commit -am "Q2: change axis labels (main branch)"

git merge new-plot -m "Q2: merge new-plot into main"
```

The two changes are on different lines of the script, so git merges them automatically.
After the merge, `plot.py` on `main` contains both the title (from `new-plot`) and the new axis labels (from `main`).
The history of the two branches can be seen with `git log --oneline --graph`.
