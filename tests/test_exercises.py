"""
Unit Tests for Exercises 1 through 7.
"""

import unittest

from exercises.ex1_unique_elements import unique_elements
from exercises.ex2_perfect_number import is_perfect_number, get_divisors
from exercises.ex3_digit_difference import digit_difference
from exercises.ex4_fibonacci import (
    fibonacci_iterative,
    fibonacci_recursive,
    fibonacci_series,
)
from exercises.ex5_anagrams import is_anagram, explain_anagram
from exercises.ex6_set_operations import (
    combine_sets_unique,
    symmetric_difference_unique,
    analyze_set_relationship,
)
from exercises.ex7_loops_and_pricing import (
    calculate_movie_ticket_price,
    filter_and_square_odds,
    format_favorite_pizzas,
    run_movie_ticket_prompt,
    run_pizza_topping_loop,
)


class TestExercises(unittest.TestCase):

    # --- Exercise 1: Unique Elements ---
    def test_unique_elements_basic(self):
        input_data = [1, 2, 2, 3, 4, 3, 1, 5]
        expected = [1, 2, 3, 4, 5]
        self.assertEqual(unique_elements(input_data), expected)

    def test_unique_elements_preserves_order(self):
        input_data = ["banana", "apple", "banana", "orange", "apple"]
        expected = ["banana", "apple", "orange"]
        self.assertEqual(unique_elements(input_data), expected)

    def test_unique_elements_unhashable_objects(self):
        input_data = [{"id": 1}, {"id": 2}, {"id": 1}, {"id": 3}]
        expected = [{"id": 1}, {"id": 2}, {"id": 3}]
        self.assertEqual(unique_elements(input_data), expected)

    def test_unique_elements_empty(self):
        self.assertEqual(unique_elements([]), [])

    # --- Exercise 2: Perfect Number ---
    def test_is_perfect_number_true(self):
        self.assertTrue(is_perfect_number(6))
        self.assertTrue(is_perfect_number(28))
        self.assertTrue(is_perfect_number(496))
        self.assertTrue(is_perfect_number(8128))

    def test_is_perfect_number_false(self):
        self.assertFalse(is_perfect_number(1))
        self.assertFalse(is_perfect_number(12))
        self.assertFalse(is_perfect_number(100))
        self.assertFalse(is_perfect_number(0))
        self.assertFalse(is_perfect_number(-28))

    def test_get_divisors(self):
        self.assertEqual(get_divisors(6), [1, 2, 3])
        self.assertEqual(get_divisors(28), [1, 2, 4, 7, 14])

    # --- Exercise 3: Digit Difference ---
    def test_digit_difference_sample(self):
        # 321 - 123 = 198
        self.assertEqual(digit_difference("213"), 198)
        self.assertEqual(digit_difference(213), 198)

    def test_digit_difference_single_digit(self):
        self.assertEqual(digit_difference(7), 0)

    def test_digit_difference_with_zeros(self):
        # "109" -> max: 910, min: 19 -> 910 - 19 = 891
        self.assertEqual(digit_difference("109"), 891)

    def test_digit_difference_invalid(self):
        with self.assertRaises(ValueError):
            digit_difference("abc")

    # --- Exercise 4: Fibonacci ---
    def test_fibonacci_values(self):
        expected_seq = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        for i, val in enumerate(expected_seq):
            self.assertEqual(fibonacci_iterative(i), val)
            self.assertEqual(fibonacci_recursive(i), val)

    def test_fibonacci_series_generation(self):
        expected_seq = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        self.assertEqual(fibonacci_series(10, recursive=False), expected_seq)
        self.assertEqual(fibonacci_series(10, recursive=True), expected_seq)

    def test_fibonacci_series_edge_cases(self):
        self.assertEqual(fibonacci_series(0), [])
        self.assertEqual(fibonacci_series(1), [0])

    # --- Exercise 5: Anagrams ---
    def test_is_anagram(self):
        self.assertTrue(is_anagram("listen", "silent"))
        self.assertTrue(is_anagram("Astronomer", "Moon starer"))
        self.assertTrue(is_anagram("Debit card", "Bad credit"))
        self.assertFalse(is_anagram("hello", "world"))
        self.assertFalse(is_anagram("apple", "pale"))

    def test_explain_anagram(self):
        explanation = explain_anagram()
        self.assertIn("ANAGRAM DEFINITION", explanation)
        self.assertIn("O(N)", explanation)

    # --- Exercise 6: Set Operations ---
    def test_combine_sets_unique(self):
        s1 = {1, 2, 3}
        s2 = {3, 4, 5}
        self.assertEqual(combine_sets_unique(s1, s2), {1, 2, 3, 4, 5})

    def test_symmetric_difference_unique(self):
        s1 = {1, 2, 3}
        s2 = {3, 4, 5}
        self.assertEqual(symmetric_difference_unique(s1, s2), {1, 2, 4, 5})

    def test_analyze_set_relationship(self):
        analysis = analyze_set_relationship({1, 2}, {2, 3})
        self.assertEqual(analysis["union"], {1, 2, 3})
        self.assertEqual(analysis["intersection"], {2})

    # --- Exercise 7: Loop Controls & Ticket Pricing ---
    def test_calculate_movie_ticket_price(self):
        self.assertEqual(calculate_movie_ticket_price(2), 0)   # under 3
        self.assertEqual(calculate_movie_ticket_price(3), 10)  # between 3 and 12
        self.assertEqual(calculate_movie_ticket_price(12), 10) # between 3 and 12
        self.assertEqual(calculate_movie_ticket_price(13), 15) # over 12
        self.assertEqual(calculate_movie_ticket_price(65), 15) # over 12

    def test_movie_ticket_prompt_simulation(self):
        inputs = ["2", "8", "25", "quit"]
        outputs = run_movie_ticket_prompt(input_stream=inputs)
        self.assertIn("Your ticket is free!", outputs[0])
        self.assertIn("$10", outputs[1])
        self.assertIn("$15", outputs[2])

    def test_pizza_topping_loop_simulation(self):
        inputs = ["mushrooms", "olives", "pepperoni", "quit"]
        result = run_pizza_topping_loop(input_stream=inputs)
        self.assertEqual(result, ["mushrooms", "olives", "pepperoni"])

    def test_format_favorite_pizzas(self):
        pizzas = ["Margherita", "Pepperoni", "BBQ Chicken"]
        lines = format_favorite_pizzas(pizzas)
        self.assertIn("I like Margherita pizza.", lines[0])
        self.assertIn("I like Pepperoni pizza.", lines[1])
        self.assertIn("I really love pizza!", lines[-1])

    def test_filter_and_square_odds(self):
        results = filter_and_square_odds(0, 9)
        # Odds in 0..9 are 1, 3, 5, 7, 9
        expected = [(1, 1), (3, 9), (5, 25), (7, 49), (9, 81)]
        self.assertEqual(results, expected)


if __name__ == "__main__":
    unittest.main()
