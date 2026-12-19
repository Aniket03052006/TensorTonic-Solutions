import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    # Write code here
    rng = np.random.default_rng(seed)
    means = []

    for _ in range (n_bootstrap):
        sample = rng.choice(x, size=len(x), replace=True)
        means.append(np.mean(sample))

    bootstrap_mean = np.mean(means)

    alpha = 1 - ci

    lower = np.percentile(means, alpha / 2 * 100)
    upper = np.percentile(means, (1 - alpha / 2) * 100)

    return {
        "bootstrap_mean": bootstrap_mean,
        "lower": lower,
        "upper": upper
    }    
    pass