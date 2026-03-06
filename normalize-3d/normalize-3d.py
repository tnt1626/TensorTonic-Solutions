import numpy as np

def normalize_3d(v):
    """
    Normalize 3D vector(s) to unit length.
    """
    v = np.array(v, float)
    
    norm = np.linalg.norm(v, axis=-1, keepdims=True)
    normalized_v = np.where(norm != 0.0, v/norm, v)
    
    return normalized_v