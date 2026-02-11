import pytest

from llm_cost_estimator import compare_models, estimate, supported_models


def test_estimate_basic_math():
    est = estimate("Hello world, this is a test prompt.", "gpt-4o", expected_output_tokens=100)
    assert est.model == "gpt-4o"
    assert est.input_tokens > 0
    assert est.output_tokens == 100
    # output cost = 100/1e6 * 10.00 = 0.001
    assert est.output_cost == pytest.approx(0.001, abs=1e-9)
    assert est.total_cost == pytest.approx(est.input_cost + est.output_cost, abs=1e-9)


def test_unknown_model_raises():
    with pytest.raises(KeyError):
        estimate("hi", "gpt-9-ultra")


def test_negative_output_raises():
    with pytest.raises(ValueError):
        estimate("hi", "gpt-4o", expected_output_tokens=-1)


def test_compare_models_sorted_cheapest_first():
    results = compare_models("Summarize the quarterly report.", expected_output_tokens=500)
    assert len(results) == len(supported_models())
    costs = [r.total_cost for r in results]
    assert costs == sorted(costs)


def test_mini_cheaper_than_flagship():
    mini = estimate("x " * 200, "gpt-4o-mini", 200)
    flagship = estimate("x " * 200, "gpt-4o", 200)
    assert mini.total_cost < flagship.total_cost


def test_new_budget_models_are_supported():
    assert "deepseek-chat" in supported_models()
    assert "llama-3-1-70b" in supported_models()
    assert "gpt-4-1" in supported_models()
    cheap = estimate("hello world", "deepseek-chat", 50)
    assert cheap.total_cost > 0
