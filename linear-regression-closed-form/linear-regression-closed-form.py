import numpy as np

def linear_regression_closed_form(X: list, y: list) -> list:
    """
    Returns the optimal weight vector as a list.
    """
    #x.T
    #np.linalg.inv
    X = np.array(X)
    y = np.array(y)

    return (np.linalg.inv(X.T @ X)) @ X.T @ y