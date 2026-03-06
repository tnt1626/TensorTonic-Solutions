import numpy as np

def entropy_node(y):
    """
    Compute entropy for a single node using stable logarithms.
    """
    if len(y) == 0: 
        return 0.0

    # divide each item to its class
    def counter(y):
        dict = {}
        for i in range(len(y)):
            if y[i] in dict:
                dict[y[i]] = dict[y[i]] + 1
            else:
                dict[y[i]] = 1
        return dict

    y = np.array(y)
    n = y.shape[0]
    entropy = 0.0
    count = counter(y)
    for key, value in count.items():
        p = value / n
        if p > 0:
            entropy = entropy - p * np.log2(p)
    return entropy