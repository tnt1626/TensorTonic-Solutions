import numpy as np

def matrix_inverse(A):
    """
    Returns: A_inv of shape (n, n) such that A @ A_inv ≈ I
    """
    # Write code here
    N = len(A)
    M = len(A[0])
    if N != M:
        return None

    matrix_A = np.array(A)
    if np.linalg.det(matrix_A) == 0:
        return None

    A_inv = np.linalg.inv(matrix_A)
    return A_inv
