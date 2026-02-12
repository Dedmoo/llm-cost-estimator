"""Cost estimation built on the tokenizer and pricing table."""
from __future__ import annotations

from dataclasses import dataclass

from .pricing import get_price, supported_models
from .tokenizer import estimate_tokens


@dataclass(frozen=True)
class CostEstimate:
    model: str
    input_tokens: int
    output_tokens: int
    input_cost: float
    output_cost: float
    total_cost: float


def _round_money(value: float) -> float:
    return round(value, 6)


def estimate(prompt: str, model: str, expected_output_tokens: int = 0) -> CostEstimate:
    """Estimate the cost of a single call.

    *expected_output_tokens* lets you budget for the completion; pass 0 to price
    only the prompt.
    """
    if expected_output_tokens < 0:
        raise ValueError("expected_output_tokens cannot be negative")

    price = get_price(model)
    input_tokens = estimate_tokens(prompt)
    output_tokens = int(expected_output_tokens)

    input_cost = _round_money(input_tokens / 1_000_000 * price.input_per_million)
    output_cost = _round_money(output_tokens / 1_000_000 * price.output_per_million)
    total = _round_money(input_cost + output_cost)

    return CostEstimate(
        model=model.strip().lower(),
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        input_cost=input_cost,
        output_cost=output_cost,
        total_cost=total,
    )


def compare_models(prompt: str, expected_output_tokens: int = 0) -> list[CostEstimate]:
    """Estimate the same call across every supported model, cheapest first."""
    estimates = [
        estimate(prompt, model, expected_output_tokens) for model in supported_models()
    ]
    return sorted(estimates, key=lambda e: e.total_cost)
