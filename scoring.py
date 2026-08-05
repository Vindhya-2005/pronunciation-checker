from Levenshtein import distance as lev_distance

def score_pronunciation(target_text, recognized_text):
    """
    Computes a pronunciation match percentage using Levenshtein distance.
    """
    target = target_text.lower().strip()
    recognized = recognized_text.lower().strip()

    if len(target) == 0:
        return 0

    dist = lev_distance(target, recognized)
    max_len = max(len(target), len(recognized))

    score = (1 - dist / max_len) * 100
    return round(score, 2)
