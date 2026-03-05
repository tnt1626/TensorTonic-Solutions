import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    x = np.array(x, float)
    score = 1 / (1 + np.e**(-x))
    return score