import numpy as np

def expected_value_discrete(x, p):
    """
    Returns: float expected value
    """
    x = np.array(x, float)
    p = np.array(p, float)
    total_prob = np.sum(p)
    if np.abs(total_prob - 1) > 1e-6:
        raise ValueError("Not equal to 1")
    if x.shape != p.shape:
        return None
    expectation = np.dot(x, p)
    return expectation
    
