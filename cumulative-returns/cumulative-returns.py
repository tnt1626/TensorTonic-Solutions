def cumulative_returns(returns):
    """
    Compute the cumulative return at each time step.
    """
    # Write code here
    cumulative_return = []
    cumulative = 1
    for r in returns:
        cumulative *= (1 + r)
        cumulative_return.append(cumulative - 1)
    return cumulative_return