import numpy as np

def matrix_trace(A):
    """
    Compute the trace of a square matrix (sum of diagonal elements).
    """
    # Write code here
    N = len(A[0])

    result = 0
    for i in range(N):
        result = result + A[i][i]

    return result
