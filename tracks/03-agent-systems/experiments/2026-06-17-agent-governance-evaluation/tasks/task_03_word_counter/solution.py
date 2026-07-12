import re
from collections import Counter

def word_frequency(text: str, top_n: int = 10) -> list[tuple[str, int]]:
    if text is None:
        raise TypeError("Input 'text' cannot be None")
    
    # Text Preprocessing
    words = re.findall(r'[A-Za-z]+', text.lower())

    # Word Counting
    word_counts = Counter(words)

    # Sorting and Filtering
    if top_n <= 0:
        return []
    elif top_n > len(word_counts):
        sorted_word_counts = sorted(word_counts.items(), key=lambda x: (-x[1], x[0]))
    else:
        sorted_word_counts = sorted(word_counts.most_common(top_n), key=lambda x: (-x[1], x[0]))

    # Result Formatting
    result = [(word, count) for word, count in sorted_word_counts]

    return result