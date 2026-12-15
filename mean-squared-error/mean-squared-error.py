import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    total = 0

    for pred, actual in zip(y_pred, y_true):
        total += (pred - actual)**2

    return total/len(y_pred)