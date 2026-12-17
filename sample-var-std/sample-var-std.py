import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    n = len(x)
    var = np.sum((x - np.mean(x)) ** 2) / (n - 1)
    sd = np.sqrt(var)

    return {"variance": var, "standard_deviation": sd}
    pass