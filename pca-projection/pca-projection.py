import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
    """
    # Write code here
    Xc = np.array(X) - np.mean(X, axis=0)
    C = Xc.T @ Xc / (np.size(X)-1)
    eigenvalues, eigenvectors = np.linalg.eigh(C)
    
    idx = np.argsort(eigenvalues)[::-1]
    eigenvectors = eigenvectors[:, idx]
  
    components = eigenvectors[:, :k]

    projected = Xc @ components

    return projected.tolist()
    pass