import pytest

import greeter


def test_REQ001_greets_given_name():
    assert greeter.greet("Alice") == "Hello, Alice!"


def test_REQ001_no_argument_greets_world():
    assert greeter.greet() == "Hello, World!"


def test_REQ001_strips_leading_and_trailing_whitespace():
    assert greeter.greet("  Bob ") == "Hello, Bob!"


@pytest.mark.parametrize("name", ["", " ", "   ", "\t\n "])
def test_REQ001_empty_or_whitespace_name_greets_world(name):
    assert greeter.greet(name) == "Hello, World!"
