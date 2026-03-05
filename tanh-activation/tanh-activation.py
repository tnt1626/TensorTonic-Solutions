import numpy as np

def tanh(x):
    """
    Implement Tanh activation function.
    """
    x = np.array(x, float)
    tanh_score = (np.e**x - np.e**(-x)) / (np.e**x + np.e**(-x))
    return tanh_score