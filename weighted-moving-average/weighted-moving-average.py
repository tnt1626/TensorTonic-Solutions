def weighted_moving_average(values, weights):
    """
    Compute the weighted moving average using the given weights.
    """
    # Write code here
    k = len(weights)
    n = len(values)
    sum_of_weights = sum(weights)
    result = [0] * (n - k + 1)
    for i in range(n - k + 1):
        for j in range(k):
            result[i] += weights[j] * values[i + j]
        result[i] /= sum_of_weights
    return result