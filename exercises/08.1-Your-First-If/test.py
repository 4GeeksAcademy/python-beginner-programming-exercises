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


ANSWERS = [
    "Give me your money!",
    "Buy me some coffee, you cheap!",
    "You are a poor guy, go away!",
]


def printed_answers(capsys, amount):
    """Run app.py with the given input and return the answers it prints."""
    with mock.patch("builtins.input", lambda *args: str(amount)):
        run()
    output = capsys.readouterr().out
    return [answer for answer in ANSWERS if answer in output]


@pytest.mark.it("Use a conditional statement")
def test_use_conditional():
    assert re.search(r"\bif\b", source())


@pytest.mark.it("With more than 100, print only: Give me your money!")
@pytest.mark.parametrize("amount", [101, 500])
def test_more_than_100(capsys, amount):
    assert printed_answers(capsys, amount) == ["Give me your money!"]


@pytest.mark.it("With more than 50 and up to 100, print only: Buy me some coffee, you cheap!")
@pytest.mark.parametrize("amount", [100, 99, 51])
def test_more_than_50(capsys, amount):
    assert printed_answers(capsys, amount) == ["Buy me some coffee, you cheap!"]


@pytest.mark.it("With 50 or less, print only: You are a poor guy, go away!")
@pytest.mark.parametrize("amount", [50, 49, 0])
def test_50_or_less(capsys, amount):
    assert printed_answers(capsys, amount) == ["You are a poor guy, go away!"]
