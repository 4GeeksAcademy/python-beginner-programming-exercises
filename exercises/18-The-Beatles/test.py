import os
import re

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def source():
    """Return the code of app.py without comments."""
    with open(APP, encoding="utf-8") as file:
        return re.sub(r"#.*", "", file.read())


LYRICS = """let it be,
let it be,
let it be,
let it be,
there will be an answer,
let it be,
let it be,
let it be,
let it be,
let it be,
whisper words of wisdom, let it be"""


@pytest.mark.it("The function sing should exist")
def test_function_exists():
    import app
    assert callable(getattr(app, "sing", None))


@pytest.mark.it("The function sing should print the lyrics")
def test_lyrics(capsys):
    import app
    capsys.readouterr()
    returned = app.sing()
    # Returning the lyrics instead of printing them is accepted too
    lyrics = returned if isinstance(returned, str) else capsys.readouterr().out
    assert [line.strip() for line in lyrics.strip().splitlines()] == LYRICS.splitlines()


@pytest.mark.it("Do not write every line by hand: repeat them with a loop")
def test_no_hardcoded_lyrics():
    assert source().lower().count("let it be") <= 5


@pytest.mark.it("Call the function sing")
def test_function_is_called():
    assert re.search(r"(?<!def )\bsing\s*\(\s*\)", source())
