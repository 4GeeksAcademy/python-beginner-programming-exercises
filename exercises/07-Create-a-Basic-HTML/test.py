import ast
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


@pytest.mark.it("Create a variable named html_document with the expected value")
def test_html_document_value():
    assert run().get("html_document") == "<html><head><title></title></head><body></body></html>"


@pytest.mark.it("Build html_document with the 8 variables, without writing the tags again")
def test_use_the_variables():
    strings = [node.value for node in ast.walk(ast.parse(source()))
               if isinstance(node, ast.Constant) and isinstance(node.value, str)]
    assert sum("<" in text for text in strings) <= 8, "Use the variables instead of writing the HTML tags"


@pytest.mark.it("Print the value of html_document on the console")
def test_output(capsys):
    run()
    assert "<html><head><title></title></head><body></body></html>\n" in capsys.readouterr().out
