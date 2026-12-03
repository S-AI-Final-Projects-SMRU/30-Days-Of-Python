"""Typed profile normalizer: a boundary-focused lab for Day 2 (R27-T002).

Day 2 teaches casting with built-in functions such as int(), str() and bool().
The boundary this lab is about: bool() of any NON-EMPTY string is True, so
bool("false") is True. A normalizer that calls bool() on text input would turn
"false" into True. This module parses the text explicitly instead.
"""

from __future__ import annotations

from typing import Any

TRUE_WORDS = {"true"}
FALSE_WORDS = {"false"}


def normalize_name(value: Any) -> str:
    """Strip surrounding spaces; reject non-strings and empty/blank names."""
    if not isinstance(value, str):
        raise TypeError(f"name must be a string, got {type(value).__name__}")
    name = value.strip()
    if name == "":
        raise ValueError("name must not be empty")
    return name


def normalize_age(value: Any) -> int:
    """Convert an int or a string of digits to int; reject words like "twenty"."""
    if isinstance(value, bool):  # bool is a subclass of int, so check it first
        raise TypeError("age must not be a bool")
    if isinstance(value, int):
        age = value
    elif isinstance(value, str):
        text = value.strip()
        if text == "":
            raise ValueError("age must not be empty")
        if not (text.isascii() and text.isdigit()):
            raise ValueError(f"age must be a whole number, got {value!r}")
        age = int(text)
    else:
        raise TypeError(f"age must be int or str, got {type(value).__name__}")
    if age < 0:
        raise ValueError("age must not be negative")
    return age


def normalize_active(value: Any) -> bool:
    """Parse "true"/"false" explicitly. Never use bool() on a string."""
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        text = value.strip().lower()
        if text in TRUE_WORDS:
            return True
        if text in FALSE_WORDS:
            return False
        raise ValueError(f"active must be 'true' or 'false', got {value!r}")
    raise TypeError(f"active must be bool or str, got {type(value).__name__}")


def normalize_profile(record: dict[str, Any]) -> dict[str, Any]:
    """Return a new dict with typed name, age and active fields."""
    missing = [key for key in ("name", "age", "active") if key not in record]
    if missing:
        raise ValueError(f"missing field(s): {', '.join(missing)}")
    return {
        "name": normalize_name(record["name"]),
        "age": normalize_age(record["age"]),
        "active": normalize_active(record["active"]),
    }


if __name__ == "__main__":
    raw = {"name": " Ada ", "age": "20", "active": "false"}
    print("Input:          ", raw)
    print("bool('false') = ", bool("false"), "<- the boundary this lab avoids")
    print("Normalized:     ", normalize_profile(raw))
    try:
        normalize_profile({"name": "Ada", "age": "twenty", "active": "true"})
    except ValueError as error:
        print("age='twenty':    rejected ->", error)
