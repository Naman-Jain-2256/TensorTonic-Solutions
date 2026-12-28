def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    relevant = list(set(relevant))

    intersection = [ ele for ele in recommended[:k] if ele in relevant]
    return [len(intersection)/k, len(intersection)/len(relevant)]