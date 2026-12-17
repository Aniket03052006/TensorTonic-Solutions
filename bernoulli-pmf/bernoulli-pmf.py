import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    pmf = []
    for i in x:
        if (i==0):
            pmf.append(1-p)
        elif (i==1):
            pmf.append(p)
        else:
            pmf.append(0)
    mean = p
    var = p * (1-p)
    return {"pmf": pmf, "mean": mean, "variance": var}
    pass