import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.array(X)
    Xc = X - np.mean(X, axis=0)
    return (Xc.T @ Xc) / (X.shape[0] - 1)
    pass