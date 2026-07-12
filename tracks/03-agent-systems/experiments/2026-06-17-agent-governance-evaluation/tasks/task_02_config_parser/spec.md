# Task 2: Config Parser

## Specification

Implement a function `parse_config(text: str) -> dict` that parses a simplified INI-like configuration format.

## Format Rules

1. Lines are processed in order.
2. Blank lines and lines starting with `#` (after stripping leading whitespace) are ignored.
3. Section headers: `[section_name]` — must be non-empty, alphanumeric + underscore.
4. Key-value pairs: `key = value` — key must be non-empty, alphanumeric + underscore.
5. Values are strings; leading/trailing whitespace around values is stripped.
6. If a key appears twice in the same section, the later value overwrites the earlier one.
7. If a key appears before any section, it goes into a default section named `"default"`.
8. If a line does not match any of the above patterns, it is silently ignored.

## Return Value

A nested dict: `{section_name: {key: value, ...}, ...}`

## Constraints

- Standard library only.
- Function signature must be exactly `parse_config(text: str) -> dict`.
