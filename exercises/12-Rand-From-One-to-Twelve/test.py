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


@pytest.mark.it("The function get_randomInt should exist")
def test_function_exists():
    import app
    assert callable(getattr(app, "get_randomInt", None))


@pytest.mark.it("Use the function randrange()")
def test_use_randrange():
    assert re.search(r"\brandrange\s*\(", source())


@pytest.mark.it("get_randomInt should return every integer from 1 to 12, both included")
def test_returns_the_whole_range():
    import app
    assert {app.get_randomInt() for _ in range(3000)} == set(range(1, 13))


@pytest.mark.it("Print the result of calling get_randomInt")
def test_output(capsys):
    run()
    assert re.search(r"\b(?:[1-9]|1[0-2])\b", capsys.readouterr().out)
