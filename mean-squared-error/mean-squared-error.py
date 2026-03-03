import numpy as np

def mean_squared_error(y_pred, y_true):
    """
    Returns: float MSE
    """
    # Write code here
    result = 0
    n = len(y_pred)
    for i in range(n):
        result = result + (y_pred[i] - y_true[i]) * (y_pred[i] - y_true[i])
    return result / n
