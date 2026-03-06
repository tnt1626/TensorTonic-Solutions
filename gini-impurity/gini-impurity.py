import numpy as np

def gini_impurity(y_left, y_right):
    """
    Compute weighted Gini impurity for a binary split.
    """
    def gini(y):
        if y.size == 0:
            return 0.0

        n = y.shape[0]
        values, counts = np.unique(y, return_counts=True)
        p = counts / n
        return 1 - np.sum(p**2)
        
    n_left, n_right = len(y_left), len(y_right)
    n = n_left + n_right
    if n == 0:
        return 0.0
    
    y_left = np.array(y_left)
    y_right = np.array(y_right)

    gini_left = gini(y_left)
    gini_right = gini(y_right)

    gini_split = (n_left * gini_left + n_right * gini_right) / n

    return gini_split