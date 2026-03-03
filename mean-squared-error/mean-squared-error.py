import numpy as np

def mean_squared_error(y_pred, y_true):
    """
    Returns: float MSE
    """
    # Write code here
    n = len(y_pred)
    temp = [(y_pred[i] - y_true[i]) * (y_pred[i] - y_true[i]) for i in range(n)]
    return sum(temp) / n
