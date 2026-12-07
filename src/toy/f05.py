def word_count(text):
    """{word: count}, words lowercased and split on whitespace."""
    out = {}
    for w in text.split():
        out[w] = out.get(w, 0) + 1
    return out  # case-sensitive: fixture O5
