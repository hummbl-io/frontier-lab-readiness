"""Reference implementation for Task 1: Email Validator."""

import re


def validate_email(email: str) -> bool:
    if not isinstance(email, str):
        raise TypeError("email must be a string")
    if len(email) > 254:
        return False
    if email.count("@") != 1:
        return False

    local, domain = email.split("@")
    if not local or len(local) > 64:
        return False
    if not domain or len(domain) > 255:
        return False

    # Local part rules
    if local.startswith(".") or local.endswith("."):
        return False
    if ".." in local:
        return False
    if not re.match(r"^[A-Za-z0-9._-]+$", local):
        return False

    # Domain rules
    labels = domain.split(".")
    if len(labels) < 2:
        return False
    if len(labels[-1]) < 2:
        return False

    for label in labels:
        if not label or len(label) > 63:
            return False
        if label.startswith("-") or label.endswith("-"):
            return False
        if not re.match(r"^[A-Za-z0-9-]+$", label):
            return False

    return True
