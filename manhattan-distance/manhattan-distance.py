import numpy as np

def manhattan_distance(x, y):
    """
    Compute the Manhattan (L1) distance between vectors x and y.
    Must return a float.
    """
    # Write code here
    x_arr = np.array(x)
    y_arr = np.array(y)

    return np.float64(np.sum(np.abs(x_arr - y_arr)))