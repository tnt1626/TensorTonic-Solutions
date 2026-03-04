import numpy as np

def percentiles(x, q):
    """
    Compute percentiles using linear interpolation.
    """
    # typecast to float
    x = np.array(x, float)
    q = np.array(q, float)
    # sort the array
    x_sorted = np.sort(x)
    n = x.shape[0]
    index = q * (n - 1) / 100
    v_floor = np.floor(index).astype(int)
    v_ceil = np.ceil(index).astype(int)
    percentile = x_sorted[v_floor] + (x_sorted[v_ceil] - x_sorted[v_floor]) * (index - v_floor)
    return percentile