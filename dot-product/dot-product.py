import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """

    total = 0

    for i, j in zip(x,y):
        total = i*j + total
    
    return total