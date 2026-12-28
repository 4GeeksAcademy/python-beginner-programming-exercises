import os
import re
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function get_randomInt should exist")
def test_function_exists():
    import app
    assert callable(getattr(app, "get_randomInt", None))


@pytest.mark.it("get_randomInt should return an integer between 1 and 10")
def test_returns_integer_in_range():
    import app
    for _ in range(200):
        result = app.get_randomInt()
        assert isinstance(result, int), "The number should not have decimals"
        assert 1 <= result <= 10


@pytest.mark.it("get_randomInt should not always return the same number")
def test_is_random():
    import app
    assert len({app.get_randomInt() for _ in range(200)}) > 1


@pytest.mark.it("Print the result of calling get_randomInt")
def test_output(capsys):
    run()
    assert re.search(r"\b(?:[1-9]|10)\b", capsys.readouterr().out)
