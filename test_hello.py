"""Tests for hello.py — stdlib only, run with `python -m unittest -v`."""

import unittest

from hello import add, greet


class TestGreet(unittest.TestCase):
    def test_default_greeting(self) -> None:
        self.assertEqual(greet(), "Hello, crowkre!")

    def test_named_greeting(self) -> None:
        self.assertEqual(greet("west"), "Hello, west!")


class TestAdd(unittest.TestCase):
    def test_add_positive(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_add_negative(self) -> None:
        self.assertEqual(add(-1, 1), 0)


if __name__ == "__main__":
    unittest.main()
