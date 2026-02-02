def differencing(series, order):
    """
    Apply d-th order differencing to the time series.
    """
    # Write code here
    n = len(series)
    difference_result = [0] * n
    for o in range(1, order + 1):
        for i in range(o, n):
            difference_result[i] = series[i] - series[i - 1]
        series = difference_result.copy()
    return difference_result[order:]

    
    