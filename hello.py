"""Minimal module used to sanity-check this test repository."""


def greet(name: str = "crowkre") -> str:
    """Return a greeting for *name*."""
    return f"Hello, {name}!"


def add(a: int, b: int) -> int:
    """Return the sum of *a* and *b*."""
    return a + b


if __name__ == "__main__":
    print(greet())
