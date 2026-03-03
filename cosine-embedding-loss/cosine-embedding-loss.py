def cosine_embedding_loss(x1, x2, label, margin):
    """
    Compute cosine embedding loss for a pair of vectors.
    """
    # Write code here
    def length_of_vector(x):
        n = len(x)
        temp = [x[i] ** 2 for i in range(n)]
        return sum(temp) ** 0.5

    length_x1 = length_of_vector(x1)
    length_x2 = length_of_vector(x2)
    temp = [x1[i] * x2[i] for i in range(len(x1))]
    cosine_score = sum(temp) / (length_x1 * length_x2)

    if label == 1:
        return 1 - cosine_score
    return max(0, cosine_score - margin)