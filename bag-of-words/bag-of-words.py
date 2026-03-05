import numpy as np

def bag_of_words_vector(tokens, vocab):
    """
    Returns: np.ndarray of shape (len(vocab),), dtype=int
    """
    tokens = np.array(tokens)
    vocab = np.array(vocab)
    n = vocab.shape[0]

    if tokens.shape[0] == 0:
        return np.zeros(n, dtype=int)

    bool_matrix = tokens[:, None] == vocab
    counter = bool_matrix.sum(axis=0)

    return counter.astype(int)
    