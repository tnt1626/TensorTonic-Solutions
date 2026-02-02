def moving_median(values, window_size):
    """
    Compute the rolling median for each window position.
    """
    # Write code here
    n = len(values)
    result = []

    for i in range(n - window_size + 1):
        window = sorted(values[i:i+window_size])
        middle = window_size // 2
        if window_size % 2 == 0:
            median = (window[middle - 1] + window[middle]) / 2
        else:
            median = window[middle]
        result.append(median)

    return result