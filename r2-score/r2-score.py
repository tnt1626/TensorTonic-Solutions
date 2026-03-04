import numpy as np

def r2_score(y_true, y_pred) -> float:
    """
    Compute R² (coefficient of determination) for 1D regression.
    Handle the constant-target edge case:
      - return 1.0 if predictions match exactly,
      - else 0.0.
    """
    # Write code here
    y_true_arr = np.array(y_true)
    y_pred_arr = np.array(y_pred)
    mean = np.mean(y_true_arr)

    residual_sum_of_squared = np.sum((y_true_arr - y_pred_arr)**2)
    sum_of_squared = np.sum((y_true_arr - mean)**2)
    
    if sum_of_squared == np.float64(0.0):
        if np.array_equal(y_true_arr, y_pred_arr):
            return np.float64(1.0)
        return np.float64(0.0)
    return 1.0 - residual_sum_of_squared / sum_of_squared