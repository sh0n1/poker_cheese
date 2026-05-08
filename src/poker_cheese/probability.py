"""Probability helpers using Python math library."""

from math import comb


def combinations_count(n: int, r: int) -> int:
    """Return n choose r."""
    if n < 0 or r < 0:
        raise ValueError("n and r must be non-negative")
    if r > n:
        return 0
    return comb(n, r)


def exactly_k_successes_probability(trials: int, successes: int, p_success: float) -> float:
    """Binomial probability of exactly `successes` successes in `trials` trials."""
    if trials < 0 or successes < 0:
        raise ValueError("trials and successes must be non-negative")
    if successes > trials:
        return 0.0
    if not 0.0 <= p_success <= 1.0:
        raise ValueError("p_success must be between 0 and 1")

    return comb(trials, successes) * (p_success ** successes) * ((1 - p_success) ** (trials - successes))
