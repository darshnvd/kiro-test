"""
main.py - Entry point for the kiro-test project.
"""


def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}! Welcome to kiro-test."


def main():
    """Run the main program."""
    print(greet("World"))


if __name__ == "__main__":
    main()
