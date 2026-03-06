def k_means_centroid_update(points, assignments, k):
    """
    Compute new centroids as the mean of assigned points.
    """
    if not points:
        return []
    
    dimension = len(points[0])
    centroids = [[0.0] * dimension for _ in range(k)]
    counts = [0] * k

    # count total elements for each class
    for point, assignment in zip(points, assignments):
        counts[assignment] += 1
        for i in range(len(point)):
            centroids[assignment][i] += point[i]

    # compute the average value for each centroid
    for i in range(k):
        if counts[i] > 0:
            for j in range(dimension):
                centroids[i][j] /= counts[i]

    return centroids
        