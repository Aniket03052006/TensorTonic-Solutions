
import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    A = np.array(A, dtype=float)
    n = A.shape[0]

    aug = np.hstack((A, np.eye(n)))

    for col in range(n):
        pivot = col + np.argmax(np.abs(aug[col:, col]))

        if abs(aug[pivot, col]) < 1e-12:
            return None

        aug[[col, pivot]] = aug[[pivot, col]]

        aug[col] = aug[col] / aug[col, col]

        for row in range(n):
            if row != col:
                factor = aug[row, col]
                aug[row] -= factor * aug[col]

    return aug[:, n:]
