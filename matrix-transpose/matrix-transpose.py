import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    n = len(A)
    p = len(A[0])
    A_T = [[0]*n for i in range(p)]
    for i in range(p):
        for j in range(n):
            A_T[i][j] = A[j][i]
    return np.asarray(A_T)
