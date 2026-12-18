# Exam exercises 

Scientific Computing with Python.
Each folder contains the exercises for one lecture; every notebook starts with the text of the exercise, followed by the solution.

| Lecture | Exercises | Files |
|---|---|---|
| L01 – Python | Q1 Machine precision, Q9 Poker odds (with bonus module), Q12 Pascal's triangle | [L01_python](L01_python) |
| L02 – NumPy | Q2 Histograms, Q4 Bootstraps | [L02_numpy](L02_numpy) |
| L03 – Matplotlib | Q4 Climate, Q5 Subplots | [L03_matplotlib](L03_matplotlib) |
| L04 – SciPy | Q6 Condition number, Q7 Noisy signal | [L04_scipy](L04_scipy) |
| L05 – Mathematica | Q2 Integral and derivative, Q4 Initial-value problem (with scipy bonus) | [L05_mathematica](L05_mathematica) |
| L06 – Git | Q1 Time machine, Q2 Parallel universes | [L06_git](L06_git) |
| L07 – Numba and multiprocessing | Q1 The stock market, Q2 Consistent plotting | [L07_numba_multiprocessing](L07_numba_multiprocessing) |
| L08 – pytest, pip and cProfile | Q3 How do professionals do it?, Q4 So slow | [L08_pytest_pip_cprofile](L08_pytest_pip_cprofile) |

## Details

**L01 – Python**
- `Q01_machine_precision.ipynb`: machine epsilon by halving `eps` until `1 + eps == 1`.
- `Q09_poker_odds.ipynb` + `poker.py`: Monte Carlo estimate of the probability of a three of a kind; the `Card` and `Deck` classes and the simulation are in the module `poker.py` (bonus).
- `Q12_pascal_triangle.ipynb`: rows of Pascal's triangle and centered printing.

**L02 – NumPy**
- `Q02_histograms.ipynb`: download `sample.txt` with `requests`, read it with `np.loadtxt`, histogram with `np.histogram`.
- `Q04_bootstraps.ipynb`: bootstrapped 95% confidence interval on the mean of Gaussian data with outliers.

**L03 – Matplotlib**
- `Q04_climate.ipynb`: NASA temperature data, smoothed curve as a line and yearly values as blue/red points.
- `Q05_subplots.ipynb`: a function and its first and second numerical derivatives in three vertical panels.

**L04 – SciPy**
- `Q06_condition_number.ipynb`: solving `Hx = b` with Hilbert matrices; error and condition number as a function of the size, `solve` vs `lstsq`.
- `Q07_noisy_signal.ipynb`: smoothing noisy data by convolution with a normalized Gaussian.

**L05 – Mathematica**
- `Q02_integral_derivative.nb`: integral of `sin(x) e^(-x)` and derivative of the result.
- `Q04_airy_dsolve_ndsolve.nb`: `y'' - x y = 0` solved with `DSolve` (Airy function) and `NDSolve`, compared in a plot.
- `Q04_airy_bonus_scipy.ipynb`: bonus, the same problem solved with `scipy.integrate.solve_ivp`, checking result and speed.

**L06 – Git**
- The exercises are in the git history of this repository; `L06_git/README.md` describes the commands used.
- `q1_time_machine/function.py`: four commits, `git diff` between them and recovery of the original version with `git checkout`.
- `q2_parallel_universes/plot.py`: title added on the branch `new-plot`, axis labels changed on `main`, then merged.

**L07 – Numba and multiprocessing**
- `Q01_stock_market.ipynb`: Markov chain of the stock market, pure python vs numba.
- `Q02_consistent_plotting.ipynb`: the `@myplot` decorator that sets the plot style and saves every figure to pdf (`sine.pdf`, `gaussian.pdf`).

**L08 – pytest, pip and cProfile**
- `Q03_how_professionals_do_it.md`: development workflow and testing strategy of NumPy.
- `Q04_so_slow.ipynb`: profiling of the poker code of L01 with `cProfile`, and rewrite of the bottleneck with numpy arrays.
