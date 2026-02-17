"""Model pricing table.

Prices are expressed in USD per 1,000,000 tokens and are illustrative defaults
for planning purposes. Update them to match your provider's current rate card.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ModelPrice:
    """Price per 1M tokens, split by input (prompt) and output (completion)."""

    input_per_million: float
    output_per_million: float


MODEL_PRICING: dict[str, ModelPrice] = {
    "gpt-4o": ModelPrice(2.50, 10.00),
    "gpt-4o-mini": ModelPrice(0.15, 0.60),
    "gpt-4-1": ModelPrice(2.00, 8.00),
    "gpt-4.1": ModelPrice(2.00, 8.00),
    "claude-3-5-sonnet": ModelPrice(3.00, 15.00),
    "claude-3-5-haiku": ModelPrice(0.80, 4.00),
    "gemini-1-5-pro": ModelPrice(1.25, 5.00),
    "gemini-1-5-flash": ModelPrice(0.075, 0.30),
    "deepseek-chat": ModelPrice(0.27, 1.10),
    "llama-3-1-70b": ModelPrice(0.90, 0.90),
}


def supported_models() -> list[str]:
    return sorted(MODEL_PRICING)


def get_price(model: str) -> ModelPrice:
    key = model.strip().lower()
    if key not in MODEL_PRICING:
        raise KeyError(
            f"Unknown model '{model}'. Supported: {', '.join(supported_models())}"
        )
    return MODEL_PRICING[key]
