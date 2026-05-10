"""Phone normalization and local-only matching helpers."""

from __future__ import annotations

import re


def normalize_phone(value: str) -> str:
    digits = re.sub(r"\D", "", value or "")
    if not digits:
        return ""

    if digits.startswith("00"):
        digits = digits[2:]

    if digits.startswith("62"):
        return digits

    if digits.startswith("0"):
        return "62" + digits[1:]

    if digits.startswith("8"):
        return "62" + digits

    return digits


def is_phone_match(input_value: str, valid_phone: str) -> bool:
    return normalize_phone(input_value) == normalize_phone(valid_phone)
