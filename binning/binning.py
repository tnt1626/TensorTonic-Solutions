def binning(values, num_bins):
    """
    Assign each value to an equal-width bin.
    """
    min_val = min(values)
    max_val = max(values)
    w = (max_val - min_val) / num_bins
    if w == 0.0:
        return [0] * len(values)
    
    bin_lst = [
        min((x - min_val) // w, num_bins - 1)
        for x in values
    ]
    return bin_lst