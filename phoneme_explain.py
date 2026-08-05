phoneme_explanations = {
    # Consonants
    "HH": "h sound (hello)",
    "L": "l sound (light)",
    "R": "r sound (red)",
    "Y": "y sound (you)",
    "W": "w sound (water)",
    "M": "m sound (man)",
    "N": "n sound (no)",
    "NG": "ng sound (sing)",
    "B": "b sound (bat)",
    "P": "p sound (pen)",
    "F": "f sound (fun)",
    "V": "v sound (van)",
    "S": "s sound (see)",
    "Z": "z sound (zoo)",
    "SH": "sh sound (shoe)",
    "CH": "ch sound (chair)",
    "JH": "j sound (judge)",
    "K": "k sound (kite)",
    "G": "g sound (go)",
    "T": "t sound (top)",
    "D": "d sound (dog)",

    # Vowels (ignore stress numbers)
    "AH": "uh sound (but)",
    "OW": "oh sound (go)",
    "AW": "ow sound (now)",
    "AA": "aa sound (father)",
    "AE": "short a (cat)",
    "EH": "short e (pen)",
    "IH": "short i (sit)",
    "IY": "long e (see)",
    "UH": "uh sound (book)",
    "UW": "oo sound (you)",
    "ER": "er sound (bird)",
}

def explain_phoneme(ph):
    """Strip stress numbers (e.g., AH0 → AH) and return meaning."""
    base = ''.join([c for c in ph if not c.isdigit()])
    return phoneme_explanations.get(base, "No explanation available")
