# Uncertified exploratory surrogates

These two optional scripts are optimization diagnostics, not certificate inputs. They require NumPy and SciPy. Their failure to find a negative rate above 0.09 is not a nonexistence theorem.

`explore_initial.py` uses a conservative unweighted ellipse/truncated-support moment surrogate. `explore_weighted.py` uses an idealized scalar moment-positivity allowance which has not been proved for the actual all-spin signed measures. No bound or numerical value from these scripts is used to establish the finite kappa=0.0901699 construction.

Their executed stdout is retained in `results.txt`.
