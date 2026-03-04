import math

def log_loss(y_true, y_pred, eps=1e-15):
    """
    Compute per-sample log loss.
    """
    y_true_arr = np.array(y_true)
    y_pred_arr = np.array(y_pred)
    p = np.clip(y_pred_arr, eps, 1 - eps)
    loss = -(y_true_arr * np.log(p) + (1 - y_true_arr) * np.log(1 - p))
    return list(loss)