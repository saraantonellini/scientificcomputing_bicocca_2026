# Lecture 8 – Q3: How do professionals do it?

> Pick a big git repo, say [scipy](https://github.com/scipy/scipy) or [numpy](https://github.com/numpy/numpy), and have a look at their development workflow, including their testing strategies.

I looked at **NumPy** (https://github.com/numpy/numpy), using its developer documentation and the GitHub Actions workflows in the repository. Sources are listed at the end.

---

## 1. Contribution workflow

NumPy uses the fork + pull request workflow seen in Lecture 6:

1. **Fork** `numpy/numpy` on GitHub and clone the fork (with `--recurse-submodules`, since NumPy uses git submodules).
2. Add the original repository as `upstream` (`git remote add upstream https://github.com/numpy/numpy.git`) and keep `main` in sync with it.
3. Create a **new branch with a descriptive name** for every change (e.g. `git checkout -b linspace-speedups`), never work directly on `main`.
4. Commit, **run the tests locally**, push the branch to the fork and open a **pull request**.
5. Keep the branch up to date with `git rebase upstream/main` (merging `main` into a feature branch is discouraged); interactive rebase (squash/fixup) is used to clean up one's own commits.

Some rules:
- Non-maintainers can have at most **two open (non-draft) pull requests** at a time.
- New features or API changes should first be discussed on the **numpy-discussion mailing list**; this is not needed for bug fixes or documentation.

## 2. Commit messages

Every commit message (and PR title) starts with a capitalized **acronym** saying what kind of change it is, followed by a short description; lines are at most 72 characters. Examples of acronyms:

| Acronym | Meaning |
|---|---|
| `BUG` | bug fix |
| `ENH` | enhancement (new feature) |
| `DOC` | documentation |
| `TST` | addition or modification of tests |
| `MAINT` | maintenance (refactoring, typos, ...) |
| `PERF` | performance improvement |
| `STY` | style fix (whitespace, PEP 8) |
| `CI` | continuous integration |
| `API`, `DEP` | API change, deprecation |

For example: `ENH: add functionality X to numpy.<submodule>`. The prefixes are also used to label pull requests automatically.

## 3. Code review and merging

- Reviewers comment on the pull request; to update it, the contributor commits and pushes to the same branch.
- **No change is merged without the approval of at least one core team member.**
- Reviews usually take about a week; if there is no answer, the contributor can ping the maintainers on the PR or on the mailing list.
- Changes that users will notice need a **release note**: a short file in `doc/release/upcoming_changes/`.
- Bug fixes for older versions are **backported**: the commit is cherry-picked onto a `maintenance/x.y.x` branch and a separate PR is opened against it.

## 4. Testing strategy

- **Framework:** `pytest` (NumPy moved from `nose` to `pytest` in version 1.15). Optional property-based tests use `hypothesis`.
- **Where the tests are:** every subpackage has a `tests/` folder, with one file `test_<name>.py` for each module, e.g. `numpy/xxx/tests/test_yyy.py` tests `numpy/xxx/yyy.py`. pytest finds functions named `test*` and classes named `Test*` (the same conventions seen in class).
- **Running them:** `spin test` from the command line (with options to run a single folder, the full suite, or in parallel), or `numpy.test()` from Python.
- **Assertions:** plain `assert`, plus the functions of `numpy.testing` for arrays: `assert_equal` (exact), `assert_allclose` (with a tolerance, needed for floating point numbers), `assert_array_less`. Errors and warnings are checked with `pytest.raises` and `pytest.warns`.
- **Slow tests** are marked with `@pytest.mark.slow` and run only in the "full" test suite, so that the normal tests stay fast.
- **Parametrized tests** (`@pytest.mark.parametrize`) run the same test for many inputs, e.g. several array sizes and data types.
- **Random data** in tests must use a fixed seed, so that results are reproducible.
- **Every new bug gets a regression test**, so that it cannot come back.
- **Coverage:** the goal is 100% statement coverage of each module (`spin test --coverage`).
- **Doctests:** the examples written in the docstrings are also run, to check that the documentation is correct.

## 5. Continuous integration

At every update of a pull request the CI **builds NumPy, runs the tests, measures coverage and checks the style**, and **CI must pass before a PR can be merged**. NumPy uses three CI services:

- **GitHub Actions**, for most checks. The repository contains more than 20 workflows in `.github/workflows/`, for example:
  - `linux.yml`, `macos.yml`, `windows.yml`: tests on the three operating systems;
  - `linux_blas.yml`, `linux_simd.yml`, `linux_qemu.yml`, `linux-ibm.yml`, `linux_riscv64.yml`: tests with different linear algebra libraries, CPU instruction sets and architectures;
  - `compiler_sanitizers.yml`: tests with compiler sanitizers, to find memory errors in the C code;
  - `lint.yml`: style checks;
  - `wheels.yml`: builds the installable packages;
  - `codeql.yml`, `dependency-review.yml`: security checks.
- **CircleCI**: builds a preview of the documentation and runs the docstring examples.
- **Cirrus CI**: builds packages for ARM processors (Linux aarch64 and macOS arm64).

Contributors are asked to run the tests locally first, to avoid wasting CI resources; special tags in the commit message (e.g. `[skip ci]`) skip the CI for work-in-progress commits.

## 6. Style and tools

- Python code follows **PEP 8** and is checked with **ruff** (a modern linter, doing the job of flake8/isort described in class); C code follows NEP 45.
- NumPy is built with **Meson**, driven by the `spin` tool (`spin build`, `spin test`, `spin docs`).
- All public functions need a docstring in the **NumPy docstring format**; all code needs both tests and documentation.

---

## Summary

NumPy uses, at a much larger scale, exactly the tools of Lectures 6 and 8: forks, branches and pull requests on GitHub; unit tests with pytest; continuous integration with GitHub Actions. Nobody can push directly to `main`: every change goes through a pull request that must pass all the automatic tests on many systems and be approved by a core developer, and every bug fix comes with a test that prevents the bug from coming back.

## Sources

- NumPy Contributor Guide: https://numpy.org/devdocs/dev/index.html
- Development workflow: https://numpy.org/devdocs/dev/development_workflow.html
- Testing guidelines: https://numpy.org/devdocs/reference/testing.html
- GitHub Actions workflows: https://github.com/numpy/numpy/tree/main/.github/workflows
