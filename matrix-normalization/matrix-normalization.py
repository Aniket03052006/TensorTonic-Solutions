import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    matrix = np.array(matrix, dtype=float)

    if norm_type == "l1":
        norm = np.sum(np.abs(matrix), axis=axis, keepdims=True)
    elif norm_type == "l2":
        norm = np.sqrt(np.sum(matrix ** 2, axis=axis, keepdims=True))
    else:
        norm = np.max(np.abs(matrix), axis=axis, keepdims=True)

    norm = np.maximum(norm, 1e-12)

    return matrix / norm