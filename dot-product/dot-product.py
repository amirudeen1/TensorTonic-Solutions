import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    output = 0
    for a,b in zip(x,y):
        output += a*b
    return float(output)