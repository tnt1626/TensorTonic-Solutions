import numpy as np

def linear_regression_closed_form(X, y):
    """
    Compute the optimal weight vector using the normal equation.
    """
    # convert X and y to arrays
    X = np.array(X, float)
    y = np.array(y, float)

    # compute the transpose X_T
    X_T = X.T

    # compute the products
    product_1 = np.dot(X_T, X)
    product_2 = np.dot(X_T, y)

    # compute the inverse
    inv = np.linalg.inv(product_1)

    # multiply the inverse by product_2 to get w
    w = np.dot(inv, product_2)

    return w.astype(float)
    