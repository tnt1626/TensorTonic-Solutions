def simple_moving_average(values, window_size):
    """
    Compute the simple moving average of the given values.
    """
    # Write code here
    sma_lst = []
    n = len(values)
    for i in range(n - window_size + 1):
        sma_lst.append(sum(values[i:i+window_size]) / window_size)
    return sma_lst