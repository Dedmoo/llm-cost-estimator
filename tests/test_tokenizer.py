from llm_cost_estimator import estimate_tokens


def test_empty_string_is_zero():
    assert estimate_tokens("") == 0
    assert estimate_tokens("   \n\t ") == 0


def test_non_empty_is_at_least_one():
    assert estimate_tokens("hi") >= 1


def test_scales_with_length():
    short = estimate_tokens("The quick brown fox.")
    long = estimate_tokens("The quick brown fox. " * 50)
    assert long > short


def test_reasonable_range_for_paragraph():
    text = "The quick brown fox jumps over the lazy dog. " * 10
    tokens = estimate_tokens(text)
    # ~90 words -> expect roughly 90-150 tokens
    assert 80 <= tokens <= 200


def test_none_raises():
    import pytest

    with pytest.raises(TypeError):
        estimate_tokens(None)
