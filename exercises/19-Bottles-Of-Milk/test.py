import os
import re

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def source():
    """Return the code of app.py without comments."""
    with open(APP, encoding="utf-8") as file:
        return re.sub(r"#.*", "", file.read())


def expected_song():
    lines = []
    for number in range(99, 0, -1):
        bottles = f"{number} bottle{'s' if number > 1 else ''} of milk"
        left = number - 1
        remaining = f"{left if left else 'no more'} bottle{'s' if left != 1 else ''} of milk"
        lines.append(f"{bottles} on the wall, {bottles}.")
        lines.append(f"Take one down and pass it around, {remaining} on the wall.")
    lines.append("No more bottles of milk on the wall, no more bottles of milk.")
    lines.append("Go to the store and buy some more, 99 bottles of milk on the wall.")
    return lines


@pytest.mark.it("The function number_of_bottles should exist")
def test_function_exists():
    import app
    assert callable(getattr(app, "number_of_bottles", None))


@pytest.mark.it("The function should print the lyrics of the song")
def test_lyrics(capsys):
    import app
    capsys.readouterr()
    app.number_of_bottles()
    # Spaces and line breaks are not compared, only the words
    assert capsys.readouterr().out.split() == " ".join(expected_song()).split()


@pytest.mark.it("Call the function number_of_bottles")
def test_function_is_called():
    assert re.search(r"(?<!def )\bnumber_of_bottles\s*\(\s*\)", source())
