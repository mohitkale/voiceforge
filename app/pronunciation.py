"""Opt-in literal spoken forms for individual synthesis requests."""

from __future__ import annotations

import re
import unicodedata


def _joins_word(char: str) -> bool:
    # Python's regex word boundaries treat vowel signs and viramas as separators.
    return unicodedata.category(char).startswith("M") or char in ("\u200c", "\u200d")


def apply_pronunciations(text: str, entries: dict[str, str]) -> str:
    """Replace complete, case-sensitive phrases once, preferring longer matches."""
    if not entries:
        return text

    # Escape all input. A single pass prevents replacements from cascading.
    alternatives = "|".join(re.escape(key) for key in sorted(entries, key=len, reverse=True))
    pattern = re.compile(r"(?<!\w)(?:" + alternatives + r")(?!\w)")

    def replace(match: re.Match[str]) -> str:
        key = match.group()
        start, end = match.span()
        if (start and _joins_word(text[start - 1])) or (end < len(text) and _joins_word(text[end])):
            return key
        # Avoid changing the fractional or thousands component of a number.
        if (
            key[0].isdigit() and start >= 2
            and text[start - 1] in ".," and text[start - 2].isdigit()
        ):
            return key
        if (
            key[-1].isdigit() and end + 1 < len(text)
            and text[end] in ".," and text[end + 1].isdigit()
        ):
            return key
        return entries[key]

    return pattern.sub(replace, text)
