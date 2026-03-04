import numpy as np
from scipy.special import comb

def binomial_pmf_cdf(n, p, k):
    """
    Compute Binomial PMF and CDF.
    """
    # sub-function to cumpute pmf
    def compute_pmf(n, p, i):
        return comb(n, i) * p**i * (1 - p)**(n - i)

    # compute pmf
    pmf = compute_pmf(n, p, k)

    # compute cdf
    cdf = 0
    for i in range(0, k + 1):
        cdf = cdf + compute_pmf(n, p, i)
        
    return pmf, cdf