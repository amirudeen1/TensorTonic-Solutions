import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """

    mean = sum(x) / len(x)
    total = 0
    for num in x:
        total += (num - mean)**2
    var = total / (len(x) - 1)
    std = var**0.5

    return {"variance": var, "standard_deviation": std}