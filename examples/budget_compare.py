"""Compare the cost of the same prompt across every supported model."""
from llm_cost_estimator import compare_models

PROMPT = "Draft a one-page risk summary for a retail banking product launch."
OUTPUT_TOKENS = 450

if __name__ == "__main__":
    for row in compare_models(PROMPT, expected_output_tokens=OUTPUT_TOKENS):
        print(f"{row.model:<22} ${row.total_cost:.6f}")
