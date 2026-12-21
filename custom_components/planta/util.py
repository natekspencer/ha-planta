"""Planta utilities."""

from __future__ import annotations

import re


def snakecase(value: str) -> str:
    """Convert a string to snake_case.

    Entity keys, and therefore unique ids, are built from this output, so it must
    stay identical to `stringcase.snakecase`, which it replaced.
    """
    value = re.sub(r"[-.\s]", "_", value)
    return value[:1].lower() + re.sub(
        r"[A-Z]", lambda match: f"_{match.group().lower()}", value[1:]
    )
