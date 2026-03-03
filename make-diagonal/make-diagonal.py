import numpy as np

def make_diagonal(v):
    """
    Returns: (n, n) NumPy array with v on the main diagonal
    """
    # Write code here
    N = len(v)

    matrix = np.zeros((N, N))
    
    matrix[np.arange(N), np.arange(N)] = np.array(v)

    return matrix