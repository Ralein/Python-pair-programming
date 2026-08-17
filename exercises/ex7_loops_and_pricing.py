"""
Exercise 7: Loop Controls, Movie Theater Ticket Pricing, and Pizza Systems

Consolidates the loop exercises with modular separation of business logic and interactive CLI flows:
1. Movie Theater Ticket Pricing by Age.
2. Pizza Topping Interactive Loop.
3. Favorite Pizza Formatter.
4. Square and Divisibility Loop.
"""

from typing import Dict, Generator, List, Optional, Tuple, Union


# ==========================================
# 1. Movie Theater Ticket Pricing Logic
# ==========================================
def calculate_movie_ticket_price(age: int) -> int:
    """
    Computes ticket price based on age tier:
    - Under age 3: Free ($0)
    - Age 3 through 12: $10
    - Over age 12: $15

    Args:
        age: Age in years.

    Returns:
        int: Ticket cost in USD.

    Raises:
        ValueError: If age is negative.
    """
    if age < 0:
        raise ValueError(f"Age cannot be negative: {age}")
    if age < 3:
        return 0
    elif 3 <= age <= 12:
        return 10
    else:
        return 15


def _format_ticket_message(user_input: str) -> Tuple[str, bool]:
    """
    Parses user input and returns (message, should_exit).
    """
    cleaned = user_input.strip()
    if cleaned.lower() in ("quit", "q", "exit"):
        return "Exiting ticket counter.", True

    try:
        age = int(cleaned)
        price = calculate_movie_ticket_price(age)
        if price == 0:
            return "Your ticket is free!", False
        return f"Your movie ticket costs ${price}.", False
    except ValueError:
        return f"Invalid age input: {user_input}. Please enter a valid number.", False


def run_movie_ticket_prompt(input_stream: Optional[List[str]] = None) -> List[str]:
    """
    Simulates or runs the interactive ticket pricing loop.
    Accepts an optional input_stream for automated testing or interactive input.
    """
    outputs = []
    inputs = list(reversed(input_stream)) if input_stream is not None else None

    while True:
        if inputs is not None:
            if not inputs:
                break
            raw_input = inputs.pop()
        else:
            raw_input = input("Enter age (or 'quit' to exit): ")

        msg, should_exit = _format_ticket_message(raw_input)
        outputs.append(msg)
        if inputs is None:
            print(msg)

        if should_exit:
            break

    return outputs


# ==========================================
# 2. Pizza Topping Loop
# ==========================================
def run_pizza_topping_loop(input_stream: Optional[List[str]] = None) -> List[str]:
    """
    Prompts user for pizza toppings until 'quit' is entered.
    """
    toppings_added: List[str] = []
    inputs = list(reversed(input_stream)) if input_stream is not None else None

    while True:
        if inputs is not None:
            if not inputs:
                break
            raw_input = inputs.pop()
        else:
            raw_input = input("Enter a pizza topping (or 'quit' to finish): ")

        topping = raw_input.strip()
        if topping.lower() in ("quit", "q", "exit"):
            break

        if topping:
            msg = f"I'll add {topping} to your pizza!"
            toppings_added.append(topping)
            if inputs is None:
                print(msg)

    return toppings_added


# ==========================================
# 3. Favorite Pizzas Formatter
# ==========================================
def format_favorite_pizzas(pizzas: List[str]) -> List[str]:
    """
    Formats favorite pizza sentences and concluding love of pizza.
    """
    if not pizzas:
        return ["I haven't chosen any favorite pizzas yet!"]

    lines = []
    for pizza in pizzas:
        lines.append(f"I like {pizza} pizza.")

    lines.append("\nPizza is one of my all-time favorite meals.")
    lines.append("I love the crispy crust, fresh mozzarella, and endless topping choices.")
    lines.append("I really love pizza!")
    return lines


# ==========================================
# 4. Square & Divisibility Filter Loop
# ==========================================
def filter_and_square_odds(start: int = 0, end: int = 9) -> List[Tuple[int, int]]:
    """
    Iterates over range [start, end], squares each number.
    If the number is divisible by 2 (even), continues loop;
    otherwise collects (number, square).

    Returns:
        List of (odd_number, square) pairs.
    """
    results: List[Tuple[int, int]] = []
    for num in range(start, end + 1):
        if num % 2 == 0:
            continue
        square = num ** 2
        results.append((num, square))
    return results
