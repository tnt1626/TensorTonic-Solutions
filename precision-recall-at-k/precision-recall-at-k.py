def precision_recall_at_k(recommended, relevant, k):
    """
    Compute precision@k and recall@k for a recommendation list.
    """
    hits = 0
    for i in range(k):
        if recommended[i] in relevant:
            hits = hits + 1

    precision = hits / k
    recall = hits / len(relevant)

    return [precision, recall]
    