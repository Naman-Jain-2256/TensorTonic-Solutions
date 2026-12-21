import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    transpose = np.zeros((len(A[0]),len(A)), dtype=int)
    for i in range(len(A)):
        for j in range(len(A[0])):
            transpose[j][i] = A[i][j]

    return np.array(transpose)
