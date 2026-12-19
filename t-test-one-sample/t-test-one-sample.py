import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    arr = np.asarray(x, dtype=float)
    n = arr.size
    if n < 2:
        return 0.0

    diff = np.mean(arr) - mu0
    s = np.std(arr, ddof=1)

    if s == 0:
        if diff == 0:
            return 0.0
        return float("inf") if diff > 0 else float("-inf")

    t = diff / (s / np.sqrt(n))
    return float(t)