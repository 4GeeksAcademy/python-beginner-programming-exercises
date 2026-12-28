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


@pytest.mark.it("Create a variable called 'name' with the value 'Yellow'")
def test_variable_value():
    assert run().get("name") == "Yellow"


@pytest.mark.it("Print the value of the variable on the console")
def test_print_variable(capsys):
    run()
    assert "Yellow\n" in capsys.readouterr().out


@pytest.mark.it("Use the function print()")
def test_use_print():
    assert re.search(r"\bprint\s*\(", source())
