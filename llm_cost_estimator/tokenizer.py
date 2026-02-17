"""Lightweight, dependency-free token estimation.

This is a heuristic approximation, not a model-exact tokenizer. It blends a
character-based estimate (~4 chars/token) with a word-based estimate, which
tracks real tokenizers closely enough for budgeting and cost planning.
"""
from __future__ import annotations

import re

_WORD_RE = re.compile(r"\w+|[^\w\s]", re.UNICODE)

# Empirically, English average is roughly 1.0-1.3 tokens per whitespace word
# and ~4 characters per token. We use 1.3 so short prompts are not under-estimated.
_TOKENS_PER_WORD = 1.3
_CHARS_PER_TOKEN = 4.0


def estimate_tokens(text: str) -> int:
    """Estimate the number of tokens in *text*.

    Returns 0 for empty input. The estimate is the average of a word-based and
    a character-based approximation, rounded to the nearest integer with a
    floor of 1 for any non-empty string.
    """
    if text is None:
        raise TypeError("text must be a string")
    stripped = text.strip()
    if not stripped:
        return 0

    words = _WORD_RE.findall(stripped)
    word_estimate = len(words) * _TOKENS_PER_WORD
    char_estimate = len(stripped) / _CHARS_PER_TOKEN

    estimate = round((word_estimate + char_estimate) / 2)
    return max(1, estimate)
