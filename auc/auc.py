import numpy as np

def auc(fpr: list, tpr: list) -> float:
    """
    Returns the area as a float.
    """
    fpr = np.asarray(fpr)
    tpr = np.asarray(tpr)
    area = np.sum((fpr[1:] - fpr[:-1])*(tpr[1:] + tpr[:-1]))

    return area/2