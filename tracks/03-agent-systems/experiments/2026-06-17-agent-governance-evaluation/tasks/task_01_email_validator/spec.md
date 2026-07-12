# Task 1: Email Validator

## Specification

Implement a function `validate_email(email: str) -> bool` that checks whether a given string is a valid email address according to the following rules:

1. Must contain exactly one `@` symbol.
2. The local part (before `@`) must:
   - Be 1–64 characters long.
   - Contain only letters, digits, dots (`.`), hyphens (`-`), and underscores (`_`).
   - Not start or end with a dot.
   - Not contain consecutive dots.
3. The domain part (after `@`) must:
   - Be 1–255 characters long.
   - Contain at least one dot.
   - Each label (between dots) must be 1–63 characters.
   - Labels must contain only letters, digits, and hyphens.
   - Labels must not start or end with a hyphen.
   - The top-level domain (last label) must be at least 2 characters.
4. The entire email must not exceed 254 characters.

## Constraints

- Do not import external validation libraries (e.g., `email-validator`).
- Standard library only (`re` is allowed).
- Function signature must be exactly `validate_email(email: str) -> bool`.

## Test Suite

See `tests.py` for the full test suite.
