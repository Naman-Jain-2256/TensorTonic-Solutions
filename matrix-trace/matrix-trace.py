import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    a = np.asarray(A,dtype=float)
    diag_sum = 0.0
    for i in range(len(a)):
        diag_sum += a[i,i] 
    return diag_sum