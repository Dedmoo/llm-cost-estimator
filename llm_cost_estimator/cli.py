"""Command-line interface for the LLM cost estimator."""
from __future__ import annotations

import argparse
import sys

from .estimator import compare_models, estimate
from .pricing import supported_models


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="llm-cost-estimator",
        description="Estimate token usage and cost for an LLM prompt.",
    )
    parser.add_argument("prompt", help="Prompt text (or '-' to read from stdin).")
    parser.add_argument(
        "-m",
        "--model",
        help="Model name. Omit to compare all supported models.",
    )
    parser.add_argument(
        "-o",
        "--output-tokens",
        type=int,
        default=0,
        help="Expected number of completion tokens.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    prompt = sys.stdin.read() if args.prompt == "-" else args.prompt

    try:
        if args.model:
            est = estimate(prompt, args.model, args.output_tokens)
            print(f"model:         {est.model}")
            print(f"input tokens:  {est.input_tokens}")
            print(f"output tokens: {est.output_tokens}")
            print(f"total cost:    ${est.total_cost:.6f}")
            return 0

        print(f"Comparing {len(supported_models())} models:\n")
        for est in compare_models(prompt, args.output_tokens):
            print(f"  {est.model:<22} ${est.total_cost:.6f}")
        return 0
    except (KeyError, ValueError, TypeError) as ex:
        print(f"error: {ex}", file=sys.stderr)
        if isinstance(ex, KeyError):
            print("supported:", ", ".join(supported_models()), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
