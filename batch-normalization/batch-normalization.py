import numpy as np

def batch_norm_forward(x, gamma, beta, eps=1e-5):
    """
    Forward-only BatchNorm for (N,D) or (N,C,H,W).
    """
    x = np.asarray(x, dtype=float)
    gamma = np.asarray(gamma, dtype=float)
    beta = np.asarray(beta, dtype=float)

    if x.ndim==2:
        mu = np.mean(x, axis=0, keepdims=True)
        sigma = np.var(x, axis=0, keepdims=True)
        x_hat = (x - mu) / np.sqrt(sigma + eps)
        y_i = gamma[None, :] * x_hat + beta[None, :]
    elif x.ndim==4:
        mu = np.mean(x, axis=(0,2,3), keepdims=True)
        sigma = np.var(x, axis=(0,2,3), keepdims=True)
        x_hat = (x - mu) / np.sqrt(sigma + eps)
        y_i = gamma[None,:,None,None] * x_hat + beta[None,:,None,None]
    
    return y_i