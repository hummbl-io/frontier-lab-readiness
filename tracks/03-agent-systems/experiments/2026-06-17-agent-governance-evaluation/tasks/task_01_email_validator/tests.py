"""Test suite for Task 1: Email Validator.

Run with: python -m pytest tests.py -v
"""

import pytest

# The implementation module will be imported dynamically or placed here.
# For evaluation, the agent-generated code is placed in solution.py
from solution import validate_email


def test_valid_simple():
    assert validate_email("user@example.com") is True


def test_valid_with_dots():
    assert validate_email("first.last@example.co.uk") is True


def test_valid_with_hyphen_local():
    assert validate_email("user-name@example.com") is True


def test_valid_with_underscore_local():
    assert validate_email("user_name@example.com") is True


def test_valid_with_plus_local():
    # Note: plus is not in the allowed spec; this should fail
    assert validate_email("user+tag@example.com") is False


def test_missing_at():
    assert validate_email("userexample.com") is False


def test_multiple_ats():
    assert validate_email("user@@example.com") is False


def test_empty_local():
    assert validate_email("@example.com") is False


def test_empty_domain():
    assert validate_email("user@") is False


def test_local_too_long():
    local = "a" * 65
    assert validate_email(f"{local}@example.com") is False


def test_domain_too_long():
    domain = "a" * 256
    assert validate_email(f"user@{domain}") is False


def test_local_starts_with_dot():
    assert validate_email(".user@example.com") is False


def test_local_ends_with_dot():
    assert validate_email("user.@example.com") is False


def test_local_consecutive_dots():
    assert validate_email("user..name@example.com") is False


def test_domain_no_dot():
    assert validate_email("user@example") is False


def test_domain_label_too_long():
    label = "a" * 64
    assert validate_email(f"user@{label}.com") is False


def test_domain_starts_with_hyphen():
    assert validate_email("user@-example.com") is False


def test_domain_ends_with_hyphen():
    assert validate_email("user@example-.com") is False


def test_tld_too_short():
    assert validate_email("user@example.c") is False


def test_overall_too_long():
    email = "a" * 64 + "@" + "b" * 189 + ".com"
    assert validate_email(email) is False


def test_valid_numeric_local():
    assert validate_email("123@example.com") is True


def test_valid_numeric_domain():
    assert validate_email("user@123.456.789.012") is False  # IP-like not allowed


def test_empty_string():
    assert validate_email("") is False


def test_none_input():
    with pytest.raises(TypeError):
        validate_email(None)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
