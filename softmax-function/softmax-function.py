import numpy as np

def softmax(x):
    """
    Compute the softmax of input x.
    Works for 1D or 2D NumPy arrays.
    For 2D, compute row-wise softmax.
    """
    x = np.array(x, float)
    # calculate on the last axis of the array
    max_value = np.max(x, axis=-1, keepdims=True)
    e_x = np.exp(x - max_value)
    sum_e_x = np.sum(e_x, axis=-1, keepdims=True)

    result = e_x / sum_e_x

    return result
    