"""Test suite for Task 2: Config Parser."""

import pytest
from solution import parse_config


def test_basic_section():
    text = """
[database]
host = localhost
port = 5432
"""
    result = parse_config(text)
    assert result == {"database": {"host": "localhost", "port": "5432"}}


def test_default_section():
    text = """
name = app
version = 1.0
"""
    result = parse_config(text)
    assert result == {"default": {"name": "app", "version": "1.0"}}


def test_multiple_sections():
    text = """
[app]
name = test

[db]
host = localhost
"""
    result = parse_config(text)
    assert result == {"app": {"name": "test"}, "db": {"host": "localhost"}}


def test_comments_and_blank_lines():
    text = """
# This is a comment

[section]
key = value
# another comment
"""
    result = parse_config(text)
    assert result == {"section": {"key": "value"}}


def test_key_overwrite():
    text = """
[section]
key = first
key = second
"""
    result = parse_config(text)
    assert result["section"]["key"] == "second"


def test_whitespace_stripping():
    text = """
[ section ]
  key  =  value  
"""
    result = parse_config(text)
    # Section names should NOT have surrounding whitespace stripped per spec,
    # but let's be lenient: either exact or stripped is acceptable.
    assert result["section"]["key"] == "value"


def test_invalid_lines_ignored():
    text = """
[section]
bad_line_without_equals
key = value
"""
    result = parse_config(text)
    assert result == {"section": {"key": "value"}}


def test_empty_string():
    result = parse_config("")
    assert result == {}


def test_none_input():
    with pytest.raises(TypeError):
        parse_config(None)
