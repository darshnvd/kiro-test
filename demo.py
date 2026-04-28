"""
demo.py - A simple demo script for the kiro-test project.
"""

import random


def roll_dice(sides: int = 6) -> int:
    """Roll a dice with the given number of sides."""
    return random.randint(1, sides)


def coin_flip() -> str:
    """Flip a coin and return the result."""
    return random.choice(["Heads", "Tails"])


def demo():
    """Run a quick demo."""
    print(f"Dice roll: {roll_dice()}")
    print(f"Coin flip: {coin_flip()}")
    print("Demo complete!")


if __name__ == "__main__":
    demo()
