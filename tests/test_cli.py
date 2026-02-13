from llm_cost_estimator.cli import main


def test_cli_single_model(capsys):
    code = main(["Hello there general assistant", "-m", "gpt-4o", "-o", "50"])
    out = capsys.readouterr().out
    assert code == 0
    assert "gpt-4o" in out
    assert "total cost" in out


def test_cli_compare_all(capsys):
    code = main(["Compare this prompt across models"])
    out = capsys.readouterr().out
    assert code == 0
    assert "gpt-4o-mini" in out
