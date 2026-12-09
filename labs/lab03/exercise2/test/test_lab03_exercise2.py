import contextlib
import copy
import importlib.util
import io
import os
import sys
import threading

import pytest

EXERCISE = "exercise2"
TIME_LIMIT = 10  # seconds, so a loop that never ends cannot freeze the tests

FUNCTIONS = {
    'find_station': (['stations', 'name'], [((['Central', 'Marina', 'Bukit', 'Orchard', 'Sentosa'], 'Central'), 0), ((['Central', 'Marina', 'Bukit', 'Orchard', 'Sentosa'], 'Sentosa'), 4), ((['Central', 'Marina', 'Bukit', 'Orchard', 'Sentosa'], 'Bukit'), 2), ((['Central', 'Marina', 'Bukit', 'Orchard', 'Sentosa'], 'Unknown'), -1)]),
    'count_stops': (['stations', 'start', 'end'], [((['Central', 'Marina', 'Bukit', 'Orchard', 'Sentosa'], 'Marina', 'Sentosa'), 3), ((['Central', 'Marina', 'Bukit', 'Orchard', 'Sentosa'], 'Central', 'Marina'), 1), ((['Central', 'Marina', 'Bukit', 'Orchard', 'Sentosa'], 'Central', 'Sentosa'), 4), ((['Central', 'Marina', 'Bukit', 'Orchard', 'Sentosa'], 'Bukit', 'Bukit'), 0), ((['Central', 'Marina', 'Bukit', 'Orchard', 'Sentosa'], 'Marina', 'Unknown'), -1), ((['Central', 'Marina', 'Bukit', 'Orchard', 'Sentosa'], 'Unknown', 'Bukit'), -1)]),
}

PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), EXERCISE + ".py")
_state = {}


def debugger_attached():
    # Paused on a breakpoint, the clock keeps running, so no time limit while debugging.
    return sys.gettrace() is not None or "debugpy" in sys.modules


def run_with_time_limit(task, what):
    if debugger_attached():
        return task()
    result = {}

    def target():
        try:
            result["value"] = task()
        except BaseException as error:
            result["error"] = error

    thread = threading.Thread(target=target, daemon=True)
    thread.start()
    thread.join(TIME_LIMIT)
    if thread.is_alive():
        message = f"{what} took too long (over {TIME_LIMIT} seconds) - check for a loop that never ends"
        _state["fail"] = message
        pytest.fail(message)
    if "error" in result:
        raise result["error"]
    return result.get("value")


def uses_input(error):
    return isinstance(error, OSError) and "reading from stdin" in str(error)


def load_module():
    if "fail" in _state:
        pytest.fail(_state["fail"])
    if "module" in _state:
        return _state["module"]

    def stop(message):
        _state["fail"] = message
        pytest.fail(message)

    if not os.path.isfile(PATH):
        stop(f"{EXERCISE}.py was not found in the {EXERCISE} folder")
    spec = importlib.util.spec_from_file_location("lab03_" + EXERCISE, PATH)
    module = importlib.util.module_from_spec(spec)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            run_with_time_limit(lambda: spec.loader.exec_module(module), EXERCISE + ".py")
    except Exception as error:
        if uses_input(error):
            stop(f"{EXERCISE}.py uses input() - remove it, the tests give your function its values")
        stop(f"{EXERCISE}.py did not run: {type(error).__name__}: {error}")
    _state["module"] = module
    return module


def load_function(name):
    function = getattr(load_module(), name, None)
    if not callable(function):
        pytest.fail(f"no function called {name} in {EXERCISE}.py - check the name in your def line")
    return function


def same(actual, expected):
    if isinstance(expected, bool):
        return actual is expected
    if isinstance(expected, (int, float)):
        return isinstance(actual, (int, float)) and not isinstance(actual, bool) and abs(actual - expected) < 0.01
    return actual == expected


CASES = [
    (name, args, expected)
    for name, (parameters, cases) in FUNCTIONS.items()
    for args, expected in cases
]


@pytest.mark.parametrize("name,args,expected", CASES)
def test_function(name, args, expected):
    function = load_function(name)
    parameters = FUNCTIONS[name][0]
    context = f"{name}: input " + ", ".join(f"{p}={v!r}" for p, v in zip(parameters, args))
    args = copy.deepcopy(args)  # a function that changes its list must not affect other tests
    printed = io.StringIO()
    try:
        with contextlib.redirect_stdout(printed):
            actual = run_with_time_limit(lambda: function(*args), f"{context} -> the function")
    except TypeError as error:
        if name + "()" in str(error):
            pytest.fail(f"{context} -> the function could not be called: {error}")
        pytest.fail(f"{context} -> the function crashed: TypeError: {error}")
    except Exception as error:
        if uses_input(error):
            pytest.fail(f"{name} uses input() - remove it, the values come from the parameters")
        pytest.fail(f"{context} -> the function crashed: {type(error).__name__}: {error}")
    if printed.getvalue().strip():
        pytest.fail(f"{name} prints something - it should give its answer back with return, not print it")
    hint = " (did you forget to return the result?)" if actual is None else ""
    assert same(actual, expected), f"{context} -> expected {expected!r} but got {actual!r}{hint}"
