import os
import re
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def source():
    """Return the code of app.py without comments."""
    with open(APP, encoding="utf-8") as file:
        return re.sub(r"#.*", "", file.read())


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function generate_random should exist")
def test_function_exists():
    import app
    assert callable(getattr(app, "generate_random", None))


@pytest.mark.it("generate_random should return an integer between 0 and 9")
def test_returns_integer_in_range():
    import app
    for _ in range(200):
        result = app.generate_random()
        assert isinstance(result, int)
        assert 0 <= result <= 9


@pytest.mark.it("generate_random should not always return the same number")
def test_is_random():
    import app
    assert len({app.generate_random() for _ in range(200)}) > 1


@pytest.mark.it("Use the function randint() or randrange()")
def test_use_random_function():
    assert re.search(r"\b(?:randint|randrange)\s*\(", source())


@pytest.mark.it("Print the number that the function returns")
def test_output(capsys):
    run()
    assert re.search(r"\b[0-9]\b", capsys.readouterr().out)
