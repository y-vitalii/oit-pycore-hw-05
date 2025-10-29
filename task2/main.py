import re
from typing import Callable


def generator_numbers(text: str):
    """Find and yield all real numbers separated by spaces."""    
    pattern = r'(?<!\S)[+-]?\d+(?:\.\d+)?(?!\S)'
    numbers = re.findall(pattern, text)

    for word in numbers:
        try:
            yield float(word)
        except Exception as e:
            print(f"Could not convert string '{word}' to float - {e}")

def sum_profit(text: str, func: Callable):
    """Return the total sum of all numbers found in text."""
    return sum(func(text))