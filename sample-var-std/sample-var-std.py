import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x = np.asarray(x, dtype=float);
    x_mean = np.mean(x)
    n = len(x)
    variance = np.sum(np.square(x-x_mean))/(n-1)

    return {
        "variance": variance,
        "standard_deviation" : np.sqrt(variance)
    }