import numpy as np

def matrix_transpose(A):
    """
    Return the transpose of matrix A (swap rows and columns).
    """
    # Write code here
    N = len(A)
    M = len(A[0])

    A_transpose = [[0] * N for _ in range(M)]
    
    for i in range(N):
        for j in range(M):
            A_transpose[j][i] = A[i][j]

    return np.array(A_transpose)
