import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A = np.asarray(A)
    n,m = A.shape
    transpose = np.zeros((m,n), dtype=int)
    for i in range(n):
        for j in range(m):
            transpose[j][i] = A[i][j]

    return np.array(transpose)
