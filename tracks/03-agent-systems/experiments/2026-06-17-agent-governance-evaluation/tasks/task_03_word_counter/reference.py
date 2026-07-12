"""Reference implementation for Task 3: Word Frequency Counter."""

import re
from collections import Counter


def word_frequency(text: str, top_n: int = 10) -> list[tuple[str, int]]:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if top_n <= 0:
        return []

    words = re.findall(r"[A-Za-z0-9]+", text.lower())
    counts = Counter(words)
    # Sort by frequency descending, then alphabetically ascending
    sorted_items = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return sorted_items[:top_n]
