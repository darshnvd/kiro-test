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


def magic_8_ball() -> str:
    """Return a random Magic 8-Ball response."""
    responses = [
        "It is certain",
        "Without a doubt",
        "You may rely on it",
        "Yes, definitely",
        "Reply hazy, try again",
        "Ask again later",
        "Better not tell you now",
        "Don't count on it",
        "My reply is no",
        "Very doubtful",
    ]
    return random.choice(responses)


def demo():
    """Run a quick demo."""
    print(f"Dice roll: {roll_dice()}")
    print(f"Coin flip: {coin_flip()}")
    print(f"Magic 8-Ball says: {magic_8_ball()}")
    print("Demo complete!")


if __name__ == "__main__":
    demo()
