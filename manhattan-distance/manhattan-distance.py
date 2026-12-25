import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    n = len(x)
    dist = 0
    for i in range(n):
        t = x[i] - y[i]
        dist += t if t>0 else -t;
    return dist