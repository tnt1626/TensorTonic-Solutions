def k_means_assignment(points, centroids):
    """
    Assign each point to the nearest centroid.
    """
    def euclidean_distance(point1, point2):
        distance = 0.0
        for i in range(len(point1)):
            distance = distance + (point1[i] - point2[i])**2
        return distance**0.5

    classes = []
    for point in points:
        distances = [euclidean_distance(point, centroid) for centroid in centroids]
        classes.append(distances.index(min(distances)))

    return classes