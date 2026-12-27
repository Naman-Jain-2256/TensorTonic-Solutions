import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    a_mod = np.sqrt(np.sum(np.square(a)))
    b_mod = np.sqrt(np.sum(np.square(b)))
    dot = np.dot(a,b)
    return 0 if dot == 0 else dot/(a_mod*b_mod)