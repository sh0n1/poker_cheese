import unittest

from poker_cheese import combinations_count, exactly_k_successes_probability


class TestProbabilityHelpers(unittest.TestCase):
    def test_combinations_count(self):
        self.assertEqual(combinations_count(5, 2), 10)
        self.assertEqual(combinations_count(5, 8), 0)

    def test_exactly_k_successes_probability(self):
        self.assertAlmostEqual(exactly_k_successes_probability(5, 2, 0.5), 0.3125)
        self.assertEqual(exactly_k_successes_probability(3, 4, 0.3), 0.0)

    def test_validation(self):
        with self.assertRaises(ValueError):
            exactly_k_successes_probability(3, 2, 1.2)


if __name__ == "__main__":
    unittest.main()
