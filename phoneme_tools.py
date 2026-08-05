import pronouncing

def word_to_phonemes(word):
    """
    Convert a word to phonemes using CMU dict.
    """
    phones = pronouncing.phones_for_word(word.lower())
    if not phones:
        return None
    return phones[0].split()

from phonemizer import phonemize

def get_pronunciation_guide(text):
    """
    Convert words into a readable pronunciation guide.
    Example:
        "hello" → "heh-lo"
    """

    ipa = phonemize(
        text,
        language="en-us",
        backend="espeak",
        strip=True,
        with_stress=False,
    )

    # IPA syllables split by space
    syllables = ipa.split()

    # Join with hyphen → readable form
    guide = "-".join(syllables)

    return ipa, guide
