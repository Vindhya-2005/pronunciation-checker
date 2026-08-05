# modules/pronunciation_cmu.py

import nltk
from nltk.corpus import cmudict

# Download CMU dict (first time only)
try:
    nltk.data.find("corpora/cmu")
except LookupError:
    nltk.download("cmudict")

cmu = cmudict.dict()

def get_cmu_pronunciation(word: str):
    """Return the CMU pronunciation for a single word."""
    w = word.lower()
    if w in cmu:
        # CMU returns a list of possible pronunciations, pick the first
        return " ".join(cmu[w][0])
    else:
        return f"({word})"  # Word not in CMU dict

def get_cmu_sentence_pronunciation(sentence: str):
    """Return CMU phoneme sequence for each word in sentence."""
    words = sentence.strip().split()
    return "   ".join([get_cmu_pronunciation(w) for w in words])
