import numpy as np

def relu(x):
    """
    Implement ReLU activation function.
    """
    x = np.array(x, float)
    
    return np.maximum(0, x)