import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """

    result = []
    for c in range(len(A[0])):
        new_row = []
        for r in range(len(A)):
            new_row.append(A[r][c])
        result.append(new_row)
    return result
