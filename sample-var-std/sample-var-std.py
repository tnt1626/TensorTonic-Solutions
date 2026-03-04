import numpy as np

def sample_var_std(x):
    """
    Compute sample variance and standard deviation.
    """
    n = len(x)
    x = np.array(x, float)
    mean = np.mean(x)
    var = np.sum((x - mean)**2) / (n - 1)
    std = var**0.5
    return var, std