HOMOGLYPHS = {
    "A": "А",
    "B": "В",
    "C": "С",
    "E": "Е",
    "H": "Н",
    "K": "К",
    "M": "М",
    "O": "О",
    "P": "Р",
    "T": "Т",
    "X": "Х",
    "Y": "У",
}


def normalize_homoglyphs(text: str) -> str:
    return "".join(HOMOGLYPHS.get(char, char) for char in text)
    

def normalize_letters_only(text: str) -> str:
    return "".join(char for char in text.lower() if char.isalpha())


def normalized_contains(needle: str, haystack: str) -> bool:
    normalized_haystack = normalize_letters_only(haystack)
    normalized_needle = normalize_letters_only(needle)

    if normalized_needle in normalized_haystack:
        return True

    return False
