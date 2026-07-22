# LLM Cost Estimator

A small, dependency-free Python library and CLI that estimates how many tokens a
prompt uses and how much a call will cost across popular LLM providers. Useful
for budgeting, choosing the cheapest model for a task, and adding cost guardrails
to an application before you ever hit a paid API.

- Pure standard library (no runtime dependencies)
- Heuristic token estimator that tracks real tokenizers closely enough for budgeting
- Pricing table for OpenAI, Anthropic, and Google models (easy to edit)
- Library API + command-line interface
- Fully unit tested with `pytest`

> Pricing values are illustrative defaults in USD per 1,000,000 tokens. Update
> `pricing.py` to match your provider's current rate card.

## Scope (honest)

This is a learning / portfolio library, not a billing-grade cost tracker.

| Capability | Status |
|------------|--------|
| Heuristic token estimation (word + character blend) | Implemented |
| Cost calculation from a static, editable pricing table | Implemented |
| Cross-model comparison, cheapest-first | Implemented |
| Library API + CLI | Implemented |
| Exact provider tokenizers (e.g. `tiktoken`, real BPE vocabularies) | Not included (heuristic estimate only) |
| Live/auto-updated pricing from provider APIs | Not included (static table, edit manually) |
| Usage tracking / billing integration | Not included |

## How it works

```mermaid
flowchart LR
    A[Prompt text] --> B[Token estimator]
    B -->|input tokens| D[Cost calculator]
    E[Expected output tokens] --> D
    F[(Pricing table)] --> D
    D --> G[CostEstimate\ninput / output / total]
    D --> H[compare_models\ncheapest first]
```

The token estimator blends a word-based and a character-based approximation.
The cost calculator multiplies token counts by the per-million rate for the
selected model and returns a structured result.

## Installation

```bash
git clone https://github.com/Dedmoo/llm-cost-estimator.git
cd llm-cost-estimator
pip install -r requirements-dev.txt   # only needed to run the tests
```

## Library usage

```python
from llm_cost_estimator import estimate, compare_models

est = estimate("Summarize this contract in three bullet points.",
               model="gpt-4o", expected_output_tokens=300)
print(est.total_cost)      # -> USD estimate for the call

for row in compare_models("Same prompt, all models", expected_output_tokens=300):
    print(row.model, row.total_cost)   # cheapest first
```

## CLI usage

```bash
# Single model
python -m llm_cost_estimator.cli "Explain vector databases" -m gpt-4o -o 400

# Compare every supported model (cheapest first)
python -m llm_cost_estimator.cli "Explain vector databases" -o 400

# Read the prompt from stdin
type prompt.txt | python -m llm_cost_estimator.cli - -m claude-3-5-sonnet
```

## Supported models

| Model | Input ($/1M) | Output ($/1M) |
| --- | --- | --- |
| gpt-4o | 2.50 | 10.00 |
| gpt-4o-mini | 0.15 | 0.60 |
| gpt-4-1 | 2.00 | 8.00 |
| claude-3-5-sonnet | 3.00 | 15.00 |
| claude-3-5-haiku | 0.80 | 4.00 |
| gemini-1-5-pro | 1.25 | 5.00 |
| gemini-1-5-flash | 0.075 | 0.30 |
| deepseek-chat | 0.27 | 1.10 |
| llama-3-1-70b | 0.90 | 0.90 |

## Domain model

Class-level view of the main types and how they relate (fields, operations and dependencies).

```mermaid
classDiagram
    direction TB
    class ModelPrice {
        <<dataclass>>
        +input_per_million: float
        +output_per_million: float
    }
    class CostEstimate {
        <<dataclass>>
        +model: str
        +input_tokens: int
        +output_tokens: int
        +input_cost: float
        +output_cost: float
        +total_cost: float
    }
    class pricing {
        <<module>>
        +MODEL_PRICING: dict
        +supported_models() list
        +get_price(model) ModelPrice
    }
    class tokenizer {
        <<module>>
        +estimate_tokens(text) int
    }
    class estimator {
        <<module>>
        +estimate(prompt, model, expected_output_tokens) CostEstimate
        +compare_models(prompt, expected_output_tokens) list
    }
    class cli {
        <<module>>
        +main(argv) int
    }
    pricing ..> ModelPrice
    estimator ..> CostEstimate
    estimator ..> pricing
    estimator ..> tokenizer
    cli ..> estimator
```

## Running the tests

```bash
python -m pytest -q
```

## Project layout

```
llm-cost-estimator/
├── llm_cost_estimator/
│   ├── tokenizer.py    # heuristic token estimation
│   ├── pricing.py      # model price table
│   ├── estimator.py    # cost calculation + comparison
│   └── cli.py          # command-line interface
├── tests/
└── pyproject.toml
```

## License

Released under the [MIT License](LICENSE).
