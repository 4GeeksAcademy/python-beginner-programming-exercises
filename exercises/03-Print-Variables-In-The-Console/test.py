import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("Create a variable named 'color' with the string value 'red'")
def test_color():
    assert run().get("color") == "red"


@pytest.mark.it("Create a variable named 'item' with the string value 'marker'")
def test_item():
    assert run().get("item") == "marker"


@pytest.mark.it("Print both variables together: red marker")
def test_output(capsys):
    run()
    assert "red marker\n" in capsys.readouterr().out
