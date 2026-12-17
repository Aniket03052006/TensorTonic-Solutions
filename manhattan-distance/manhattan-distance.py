import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    # Write code here
    return np.linalg.norm(np.array(x)-np.array(y), ord=1)
    pass