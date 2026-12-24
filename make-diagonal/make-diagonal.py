import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    n = len(v)
    res = np.zeros((n,n), dtype=type(v[0]))
    for i in range(n):
        res[i][i] = v[i]

    return res