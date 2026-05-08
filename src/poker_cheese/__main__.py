"""CLI entry point for quick probability examples."""

from .probability import exactly_k_successes_probability


if __name__ == "__main__":
    result = exactly_k_successes_probability(trials=5, successes=2, p_success=0.5)
    print(f"P(X=2) for X~Binomial(n=5, p=0.5): {result:.5f}")
