import numpy as np
from collections import Counter

def mean_median_mode(x):
    """
    Compute mean, median, and mode.
    """
    x = np.array(x)

    # compute mean
    mean = np.mean(x)

    # find median 
    median = np.median(x)

    # find mode
    # sort in order descending frequency and ascending value
    counter = Counter(x)
    counter_sorted = sorted(counter.items(), key=lambda x: (-x[1], x[0]))
    mode = counter_sorted[0][0]

    return mean, median, mode