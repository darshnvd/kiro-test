#!/usr/bin/env python3
"""A simple hello world script."""


def greet(name: str = "World") -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"


def main() -> None:
    """Print the greeting."""
    print(greet())


if __name__ == "__main__":
    main()
