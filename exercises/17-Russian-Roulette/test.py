import os
import runpy

import mock
import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The functions spin_chamber and fire_gun should exist")
def test_functions_exist():
    import app
    assert callable(getattr(app, "spin_chamber", None))
    assert callable(getattr(app, "fire_gun", None))


@pytest.mark.it("If the chamber and the bullet are in the same position, return: You are dead!")
def test_same_position():
    import app
    with mock.patch.object(app, "spin_chamber", return_value=app.bullet_position):
        assert app.fire_gun() == "You are dead!"


@pytest.mark.it("If the positions are different, return: Keep playing!")
def test_different_position():
    import app
    for position in range(1, 7):
        if position != app.bullet_position:
            with mock.patch.object(app, "spin_chamber", return_value=position):
                assert app.fire_gun() == "Keep playing!"


@pytest.mark.it("Print the result of calling fire_gun")
def test_output(capsys):
    run()
    output = capsys.readouterr().out
    assert "You are dead!" in output or "Keep playing!" in output
