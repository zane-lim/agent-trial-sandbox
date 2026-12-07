def chunks(xs, n):
    """xs split into lists of n (the last may be shorter)."""
    return [xs[i:i + n] for i in range(0, len(xs), n)]
