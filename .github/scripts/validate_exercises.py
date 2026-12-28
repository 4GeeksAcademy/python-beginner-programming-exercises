"""Check every exercise the way the LearnPack Python plugin runs it.

For each exercise: the official solution passes its tests, the starter file fails them,
and no test function has a repeated name (Python would keep only the last one).

Usage: python .github/scripts/validate_exercises.py [exercise prefix ...]
"""
import ast
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

EXERCISES = Path(__file__).resolve().parents[2] / "exercises"

# Same fixtures that the plugin gives to the tests
CONFTEST = '''
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "dist"))


def pytest_addoption(parser):
    parser.addoption("--stdin", action="append", default=[])


def pytest_generate_tests(metafunc):
    if "stdin" in metafunc.fixturenames:
        metafunc.parametrize("stdin", metafunc.config.getoption("stdin"))
    if "app" in metafunc.fixturenames:
        try:
            import cached_app
            app = getattr(cached_app, "execute_app", cached_app)
        except SyntaxError:
            app = lambda: None
        metafunc.parametrize("app", [app])
'''


def find_test_file(exercise):
    return next((exercise / name for name in ("test.py", "tests.py") if (exercise / name).exists()), None)


def wrap_code(code):
    """The plugin puts code without functions inside execute_app()."""
    if re.search(r"def\s[a-zA-Z]", code):
        return code
    lines = ["    " + line for line in code.splitlines()]
    return "\n".join(["def execute_app():", "    pass", *lines]) + "\n"


def run_tests(exercise, code):
    """Run the tests of the exercise with the given app.py. Return (passed, output)."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        root = Path(folder)
        copy = root / "exercises" / exercise.name
        shutil.copytree(exercise, copy)
        (copy / "app.py").write_text(code, encoding="utf-8")
        (root / "dist").mkdir()
        (root / "dist" / "cached_app.py").write_text(wrap_code(code), encoding="utf-8")
        (root / "conftest.py").write_text(CONFTEST, encoding="utf-8")
        command = [sys.executable, "-m", "pytest", "-q", "--tb=short", "--stdin=5", "-p", "no:cacheprovider"]
        try:
            result = subprocess.run(
                [*command, str(copy / find_test_file(exercise).name)],
                cwd=root, env={**os.environ, "PYTHONUTF8": "1"}, stdin=subprocess.DEVNULL,
                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60,
            )
        except subprocess.TimeoutExpired:
            return False, "The tests took more than 60 seconds"
        return result.returncode == 0, result.stdout + result.stderr


def check(exercise):
    """Return the list of problems of one exercise."""
    test_file, solution = find_test_file(exercise), exercise / "solution.hide.py"
    missing = [name for name, exists in (("test.py", test_file), ("solution.hide.py", solution.exists())) if not exists]
    if missing:
        return [f"missing {name}" for name in missing]
    problems = []
    tree = ast.parse(test_file.read_text(encoding="utf-8"))
    names = Counter(node.name for node in tree.body if isinstance(node, ast.FunctionDef))
    problems += [f"repeated test name: {name}" for name, times in names.items() if times > 1]
    passed, output = run_tests(exercise, solution.read_text(encoding="utf-8"))
    if not passed:
        problems.append("the official solution fails:\n" + output)
    if run_tests(exercise, (exercise / "app.py").read_text(encoding="utf-8"))[0]:
        problems.append("the starter file already passes the tests")
    return problems


def main():
    prefixes = tuple(sys.argv[1:]) or ("",)
    exercises = [
        folder for folder in sorted(EXERCISES.iterdir())
        if folder.is_dir() and (folder / "app.py").exists() and folder.name.startswith(prefixes)
    ]
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(check, exercises))
    for exercise, problems in zip(exercises, results):
        print(f"{'FAIL' if problems else 'ok  '} {exercise.name}")
        for problem in problems:
            print(f"     {problem}")
    failed = sum(map(bool, results))
    print(f"\n{len(exercises) - failed} of {len(exercises)} exercises are valid")
    sys.exit(1 if failed or not exercises else 0)


if __name__ == "__main__":
    main()
