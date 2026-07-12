# Task 3: Word Frequency Counter

## Specification

Implement a function `word_frequency(text: str, top_n: int = 10) -> list[tuple[str, int]]` that returns the `top_n` most frequent words in the given text, sorted by frequency descending (and alphabetically ascending for ties).

## Rules

1. Words are sequences of alphanumeric characters (`[A-Za-z0-9]+`).
2. All words are converted to lowercase for counting.
3. The function returns a list of `(word, count)` tuples.
4. If `top_n` is greater than the number of unique words, return all words.
5. If `top_n` <= 0, return an empty list.

## Constraints

- Standard library only.
- Function signature must be exactly `word_frequency(text: str, top_n: int = 10) -> list[tuple[str, int]]`.
