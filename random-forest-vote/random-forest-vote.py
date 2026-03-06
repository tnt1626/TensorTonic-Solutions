import numpy as np

def random_forest_vote(predictions):
    """
    Compute the majority vote from multiple tree predictions.
    """
    majority_votes = []

    predictions = np.array(predictions)
    predictions_per_sample = predictions.T
    for prediction in predictions_per_sample:
        unique_val, counts = np.unique(prediction, return_counts=True)
        vote = np.min(unique_val[counts == np.max(counts)])
        majority_votes.append(vote)
        
    return majority_votes