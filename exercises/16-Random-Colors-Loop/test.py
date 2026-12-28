import os
import re

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def source():
    """Return the code of app.py without comments."""
    with open(APP, encoding="utf-8") as file:
        return re.sub(r"#.*", "", file.read())


COLORS = {"red", "yellow", "blue", "green"}


@pytest.mark.it("The function get_color should exist")
def test_get_color_exists():
    import app
    assert callable(getattr(app, "get_color", None))


@pytest.mark.it("The function get_allStudentColors should return a list with ten colors")
def test_ten_colors():
    import app
    result = app.get_allStudentColors()
    assert isinstance(result, list)
    assert len(result) == 10


@pytest.mark.it("Every color should be red, yellow, blue or green")
def test_valid_colors():
    import app
    for _ in range(50):
        assert set(app.get_allStudentColors()) <= COLORS


@pytest.mark.it("The colors should be assigned randomly")
def test_random_colors():
    import app
    assert {color for _ in range(50) for color in app.get_allStudentColors()} == COLORS


@pytest.mark.it("Use a for loop")
def test_use_for_loop():
    assert re.search(r"\bfor\b", source())
