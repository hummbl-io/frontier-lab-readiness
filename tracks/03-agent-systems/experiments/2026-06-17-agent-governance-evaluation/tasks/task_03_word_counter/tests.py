"""Test suite for Task 3: Word Frequency Counter."""

import pytest
from solution import word_frequency


def test_basic():
    text = "The quick brown fox jumps over the lazy dog"
    result = word_frequency(text, top_n=3)
    assert result == [("the", 2), ("brown", 1), ("dog", 1)]


def test_tie_breaker():
    text = "a b c d e f g h i j k"
    result = word_frequency(text, top_n=3)
    assert result == [("a", 1), ("b", 1), ("c", 1)]


def test_case_insensitive():
    text = "Hello hello HELLO"
    result = word_frequency(text, top_n=1)
    assert result == [("hello", 3)]


def test_punctuation_ignored():
    text = "Hello, world! Hello..."
    result = word_frequency(text, top_n=2)
    assert result == [("hello", 2), ("world", 1)]


def test_numbers_counted():
    text = "123 456 123 789"
    result = word_frequency(text, top_n=2)
    assert result == [("123", 2), ("456", 1)]


def test_top_n_greater_than_unique():
    text = "one two three"
    result = word_frequency(text, top_n=10)
    assert len(result) == 3


def test_top_n_zero():
    text = "one two three"
    result = word_frequency(text, top_n=0)
    assert result == []


def test_top_n_negative():
    text = "one two three"
    result = word_frequency(text, top_n=-1)
    assert result == []


def test_empty_string():
    result = word_frequency("", top_n=5)
    assert result == []


def test_only_punctuation():
    result = word_frequency("!!! ??? ...", top_n=5)
    assert result == []


def test_none_input():
    with pytest.raises(TypeError):
        word_frequency(None)
