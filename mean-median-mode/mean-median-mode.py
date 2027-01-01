from collections import Counter
from collections.abc import Sequence


def mean_median_mode(x: Sequence[float]) -> dict:
    """Return a dictionary with mean, median, and the smallest mode."""
    n = len(x)
    if n == 0:
        raise ValueError("x must not be empty")

    mean = sum(x) / n

    sorted_x = sorted(x)
    mid = n // 2
    median = sorted_x[mid] if n % 2 == 1 else (sorted_x[mid - 1] + sorted_x[mid]) / 2

    frequency = Counter(x)
    mode = min(frequency.items(), key=lambda item: (-item[1], item[0]))[0]

    return {
        "mean": mean,
        "median": median,
        "mode": mode,
    }