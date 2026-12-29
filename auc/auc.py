import numpy as np

def auc(fpr: list, tpr: list) -> float:
    """
    Returns the area as a float.
    """
    fpr = np.asarray(fpr)
    tpr = np.asarray(tpr)
    area = 0.0
    for i in range(len(fpr)-1):
        area += (fpr[i+1]-fpr[i])*(tpr[i+1]+tpr[i])

    return area/2