"""Reference implementation for Task 2: Config Parser."""

import re


def parse_config(text: str) -> dict:
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    result = {}
    current_section = "default"

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        # Section header
        section_match = re.match(r"^\[(\w+)\]$", line)
        if section_match:
            current_section = section_match.group(1)
            continue

        # Key-value pair
        kv_match = re.match(r"^(\w+)\s*=\s*(.*)$", line)
        if kv_match:
            key = kv_match.group(1)
            value = kv_match.group(2).strip()
            if current_section not in result:
                result[current_section] = {}
            result[current_section][key] = value

    return result
