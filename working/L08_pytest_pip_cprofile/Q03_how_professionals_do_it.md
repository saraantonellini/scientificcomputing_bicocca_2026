# Lecture 8 – Q3: How do professionals do it?

> Pick a big git repo, say [scipy](https://github.com/scipy/scipy) or [numpy](https://github.com/numpy/numpy), and have a look at their development workflow, including their testing strategies.

I looked at **NumPy** (https://github.com/numpy/numpy), using its developer documentation and the GitHub Actions workflows in the repository

---

## Contribution workflow

NumPy uses the fork + pull request workflow seen in Lecture 6:

1. Fork `numpy/numpy` on GitHub and clone the fork (with `--recurse-submodules`, since NumPy uses git submodules).
2. Add the original repository as `upstream` (`git remote add upstream https://github.com/numpy/numpy.git`) and keep `main` in sync with it.
3. Create a new branch with a descriptive name for every change, never work directly on `main`.
4. Commit, run the tests locally, push the branch to the fork and open a pull request.
5. Keep the branch up to date with `git rebase upstream/main` (merging `main` into a feature branch is discouraged).

Some rules:
- Non-maintainers can have at most two open pull requests at a time.
- New features or API changes should first be discussed on the numpy-discussion mailing list. 

## Commit messages

Every commit message starts with an acronym saying what kind of change it is, followed by a short description. Examples of acronyms:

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

## Code review and merging

- Reviewers comment on the pull request; to update it, the contributor commits and pushes to the same branch.
- No change is merged without the approval of at least one core team member.
- Reviews usually take about a week.
- Changes that users will notice need a release note: a short file in `doc/release/upcoming_changes/`.
- Bug fixes for older versions are backported: the commit is cherry-picked onto a `maintenance/x.y.x` branch and a separate PR is opened against it.

## Testing strategy

- **Framework:** `pytest` 
- **Where the tests are:** every subpackage has a `tests/` folder, with one file `test_<name>.py` for each module.
- **Running them:** `spin test` from the command line, or `numpy.test()` from Python.
- **Assertions:** plain `assert`, plus the functions of `numpy.testing` for arrays: `assert_equal` (exact), `assert_allclose` (with a tolerance, needed for floating point numbers), `assert_array_less`. Errors and warnings are checked with `pytest.raises` and `pytest.warns`.
- **Slow tests** are marked with `@pytest.mark.slow` and run only in the "full" test suite, so that the normal tests stay fast.
- **Parametrized tests** (`@pytest.mark.parametrize`) run the same test for many inputs, e.g. several array sizes and data types.
- **Random data** in tests must use a fixed seed, so that results are reproducible.
- **Every new bug gets a regression test**, so that it cannot come back.
- **Coverage:** the goal is 100% statement coverage of each module (`spin test --coverage`).
- **Doctests:** the examples written in the docstrings are also run, to check that the documentation is correct.

## Continuous integration

At every update of a pull request the CI builds NumPy, runs the tests, measures coverage and checks the style, and CI must pass before a PR can be merged. NumPy uses three CI services:

- **GitHub Actions**, for most checks. The repository contains more than 20 workflows in `.github/workflows/`, for example:
  - `linux.yml`, `macos.yml`, `windows.yml`: tests on the three operating systems;
  - `linux_blas.yml`, `linux_simd.yml`, `linux_qemu.yml`, `linux-ibm.yml`: tests with different linear algebra libraries, CPU instruction sets and architectures;
  - `compiler_sanitizers.yml`: tests with compiler sanitizers, to find memory errors in the C code;
  - `lint.yml`: style checks;
  - `wheels.yml`: builds the installable packages;
  - `codeql.yml`, `dependency-review.yml`: security checks.
- **CircleCI**: builds a preview of the documentation and runs the docstring examples.
- **Cirrus CI**: builds packages for ARM processors (Linux aarch64 and macOS arm64).

Contributors are asked to run the tests locally first, to avoid wasting CI resources.

---

## Summary

NumPy uses, at a much larger scale, exactly the tools of Lectures 6 and 8: forks, branches and pull requests on GitHub; unit tests with pytest; continuous integration with GitHub Actions. Nobody can push directly to `main`: every change goes through a pull request that must pass all the automatic tests on many systems and be approved by a core developer, and every bug fix comes with a test that prevents the bug from coming back.

## Sources

- NumPy Contributor Guide: https://numpy.org/devdocs/dev/index.html
- Development workflow: https://numpy.org/devdocs/dev/development_workflow.html
- Testing guidelines: https://numpy.org/devdocs/reference/testing.html
- GitHub Actions workflows: https://github.com/numpy/numpy/tree/main/.github/workflows