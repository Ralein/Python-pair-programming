"""
Senior Python Pair Programming - Interactive CLI Runner & Showcase.
Demonstrates:
  1. Unique Elements Extraction
  2. Perfect Number Verification
  3. Digit Extremum Difference
  4. Fibonacci (Recursive vs Iterative)
  5. Anagram Detection & Character Profiling
  6. Set Operations & Duplication Mechanics
  7. Loop Systems (Ticket Pricing, Odd Squares, Pizza Formatter)
  8. Capstone: AI-Powered Tabular Data Cleaning Assistant
"""

import argparse
from pathlib import Path
import sys

from exercises.ex1_unique_elements import unique_elements
from exercises.ex2_perfect_number import is_perfect_number, get_divisors
from exercises.ex3_digit_difference import digit_difference
from exercises.ex4_fibonacci import fibonacci_series
from exercises.ex5_anagrams import is_anagram, explain_anagram
from exercises.ex6_set_operations import combine_sets_unique, symmetric_difference_unique
from exercises.ex7_loops_and_pricing import (
    calculate_movie_ticket_price,
    filter_and_square_odds,
    format_favorite_pizzas,
    run_movie_ticket_prompt,
    run_pizza_topping_loop,
)
from capstone.pipeline import DataCleaningPipeline


def print_banner(title: str):
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def run_exercise_1():
    print_banner("Exercise 1: Unique Elements (Order-Preserving)")
    sample = [1, 2, 2, "python", 3, 4, 3, 1, "python", {"key": "val"}, {"key": "val"}]
    print(f"Original Input: {sample}")
    result = unique_elements(sample)
    print(f"Unique Output:   {result}")


def run_exercise_2():
    print_banner("Exercise 2: Perfect Number Checker (O(sqrt(N)))")
    test_nums = [6, 12, 28, 496, 8128, 100]
    for n in test_nums:
        divs = get_divisors(n)
        perfect = is_perfect_number(n)
        status = "✅ PERFECT" if perfect else "❌ NOT PERFECT"
        print(f"Number {n:5d} -> Divisors: {divs} -> Sum: {sum(divs)} -> {status}")


def run_exercise_3():
    print_banner("Exercise 3: Largest vs Smallest Digit Permutation Difference")
    test_cases = ["213", 213, 9001, 7, "58319"]
    for val in test_cases:
        diff = digit_difference(val)
        print(f"Input: {str(val):7s} ➔ Calculated Difference: {diff}")


def run_exercise_4():
    print_banner("Exercise 4: Fibonacci Series (Recursive vs Iterative)")
    count = 12
    iter_seq = fibonacci_series(count, recursive=False)
    rec_seq = fibonacci_series(count, recursive=True)
    print(f"First {count} terms (Iterative O(1) space): {iter_seq}")
    print(f"First {count} terms (Recursive memoized):   {rec_seq}")


def run_exercise_5():
    print_banner("Exercise 5: Anagram Checker & Properties")
    print(explain_anagram())
    pairs = [
        ("listen", "silent"),
        ("Astronomer", "Moon starer"),
        ("Debit card", "Bad credit"),
        ("apple", "pale"),
    ]
    for s1, s2 in pairs:
        res = is_anagram(s1, s2)
        mark = "✅ Anagram" if res else "❌ Not Anagram"
        print(f"'{s1}' vs '{s2}' ➔ {mark}")


def run_exercise_6():
    print_banner("Exercise 6: Unique Items from Both Sets (Set Operations)")
    set_a = {"Python", "Rust", "Go", "TypeScript"}
    set_b = {"Go", "TypeScript", "C++", "Java"}
    print(f"Set A: {set_a}")
    print(f"Set B: {set_b}")
    print(f"Union (All distinct unique elements): {combine_sets_unique(set_a, set_b)}")
    print(f"Symmetric Difference (Disjoint unique):  {symmetric_difference_unique(set_a, set_b)}")


def run_exercise_7():
    print_banner("Exercise 7: Loop Controls & Ticket Pricing")
    print("\n--- 7A: Movie Ticket Pricing Tier Demo ---")
    for age in [2, 5, 12, 13, 30]:
        price = calculate_movie_ticket_price(age)
        print(f"Age {age:2d} ➔ Ticket: {'Free ($0)' if price == 0 else f'${price}'}")

    print("\n--- 7B: Square & Divisible-by-2 Filter Loop (0 through 9) ---")
    odd_squares = filter_and_square_odds(0, 9)
    for num, sq in odd_squares:
        print(f"Odd Number: {num} ➔ Square: {sq}")

    print("\n--- 7C: Favorite Pizza Sentences ---")
    pizzas = ["Margherita", "Truffle Mushroom", "Spicy Pepperoni"]
    for line in format_favorite_pizzas(pizzas):
        print(line)


def run_capstone():
    print_banner("Capstone Project: AI-Powered Tabular Data Cleaning Assistant")
    dataset_path = Path(__file__).parent / "capstone" / "demo_dataset.csv"
    if not dataset_path.exists():
        print(f"Dataset not found at {dataset_path}")
        return

    pipeline = DataCleaningPipeline()
    headers, raw_rows = pipeline.load_csv(dataset_path)

    print(f"Loaded raw dataset from '{dataset_path.name}' with {len(raw_rows)} rows.\n")
    cleaned_rows, report = pipeline.clean(headers, raw_rows)

    md_report = pipeline.generate_markdown_report(report)
    print(md_report)

    output_path = Path(__file__).parent / "capstone" / "cleaned_dataset.csv"
    pipeline.save_csv(headers, cleaned_rows, output_path)
    print(f"\n✅ Cleaned dataset successfully saved to '{output_path}'.")


def main():
    parser = argparse.ArgumentParser(description="Run Python Exercises and Capstone Project.")
    parser.add_argument("--all", action="store_true", help="Run all exercises and capstone demo.")
    parser.add_argument("--exercise", type=int, choices=range(1, 8), help="Run a specific exercise (1-7).")
    parser.add_argument("--capstone", action="store_true", help="Run the Data Cleaning Assistant capstone.")
    parser.add_argument("--interactive", action="store_true", help="Run interactive prompts (pizzas, ticket loop).")

    args = parser.parse_args()

    if args.interactive:
        print_banner("Interactive Ticket Prompt Demo")
        run_movie_ticket_prompt()
        print_banner("Interactive Pizza Topping Loop")
        toppings = run_pizza_topping_loop()
        print(f"Your custom pizza toppings: {toppings}")
        return

    if args.exercise:
        exercises_map = {
            1: run_exercise_1,
            2: run_exercise_2,
            3: run_exercise_3,
            4: run_exercise_4,
            5: run_exercise_5,
            6: run_exercise_6,
            7: run_exercise_7,
        }
        exercises_map[args.exercise]()
        return

    if args.capstone:
        run_capstone()
        return

    # Default to running all demonstrations
    run_exercise_1()
    run_exercise_2()
    run_exercise_3()
    run_exercise_4()
    run_exercise_5()
    run_exercise_6()
    run_exercise_7()
    run_capstone()


if __name__ == "__main__":
    main()
