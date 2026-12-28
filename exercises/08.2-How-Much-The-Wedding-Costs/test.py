import os
import re
import runpy

import mock
import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def source():
    """Return the code of app.py without comments."""
    with open(APP, encoding="utf-8") as file:
        return re.sub(r"#.*", "", file.read())


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


def printed_output(capsys, guests):
    """Run app.py with the given number of guests and return what it prints."""
    with mock.patch("builtins.input", lambda *args: str(guests)):
        run()
    return capsys.readouterr().out


@pytest.mark.it("Use a conditional statement to cover the other ranges")
def test_use_conditional():
    assert len(re.findall(r"\b(?:if|elif|else)\b", source())) >= 2


@pytest.mark.it("Up to 50 guests, the price should be 4000")
@pytest.mark.parametrize("guests", [20, 50])
def test_up_to_50(capsys, guests):
    assert "Your wedding will cost 4000 dollars\n" in printed_output(capsys, guests)


@pytest.mark.it("Between 51 and 100 guests, the price should be 10000")
@pytest.mark.parametrize("guests", [51, 100])
def test_up_to_100(capsys, guests):
    assert "Your wedding will cost 10000 dollars\n" in printed_output(capsys, guests)


@pytest.mark.it("Between 101 and 200 guests, the price should be 15000")
@pytest.mark.parametrize("guests", [101, 200])
def test_up_to_200(capsys, guests):
    assert "Your wedding will cost 15000 dollars\n" in printed_output(capsys, guests)


@pytest.mark.it("With more than 200 guests, the price should be 20000")
@pytest.mark.parametrize("guests", [201, 1000])
def test_more_than_200(capsys, guests):
    assert "Your wedding will cost 20000 dollars\n" in printed_output(capsys, guests)
