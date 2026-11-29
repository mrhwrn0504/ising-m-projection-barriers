"""Directed-interval existence certificate for a finite-n stationary-curve fold.

For n=500 and A={S^2>n}, enclose the derivative of the canonical stationary
ridge at beta=.70 and .80. Opposite signs, together with continuity, certify
at least one turning point between them. This does not certify uniqueness.
"""
from __future__ import annotations

import json
from decimal import Decimal
from pathlib import Path

from certify_gaussian_cycle import I, TWO
from certify_finite_n_radial_expansion import N, shell_moments


def stationary_slope(beta: I) -> tuple[I, I, I]:
    """Return lambda_*'(beta), d_n(beta), d_n'(beta) as intervals."""
    accepted_mean, accepted_variance = shell_moments(beta, accepted_only=True)
    population_mean, population_variance = shell_moments(beta, accepted_only=False)
    gap = accepted_mean - population_mean

    # Under p_beta, d E[X]/d beta = (n-1) Var(X)/2 for
    # X=(S^2-n)/(n(n-1)); apply the same identity to the fixed conditional law.
    gap_derivative = Decimal(N - 1) * (accepted_variance - population_variance) / TWO
    ridge_derivative = Decimal(N) * (
        gap_derivative / beta - gap / (beta * beta)
    ) / TWO
    return ridge_derivative, gap, gap_derivative


def main() -> None:
    beta_left = I(Decimal("0.70"), Decimal("0.70"))
    beta_right = I(Decimal("0.80"), Decimal("0.80"))
    left_slope, left_gap, left_gap_derivative = stationary_slope(beta_left)
    right_slope, right_gap, right_gap_derivative = stationary_slope(beta_right)
    assert left_slope.hi < 0
    assert right_slope.lo > 0

    result = {
        "scope": "directed-interval existence certificate for a finite-n stationary-ridge turning point",
        "n": N,
        "event": "S^2>n",
        "left_beta": beta_left.text(12),
        "left_lambda_star_derivative": left_slope.text(24),
        "left_gap": left_gap.text(20),
        "left_gap_derivative": left_gap_derivative.text(20),
        "right_beta": beta_right.text(12),
        "right_lambda_star_derivative": right_slope.text(24),
        "right_gap": right_gap.text(20),
        "right_gap_derivative": right_gap_derivative.text(20),
        "conclusion": "continuity certifies at least one stationary-ridge turning point in (0.70,0.80)",
        "scope_limit": "does not certify uniqueness, exact fold location, a schedule passage, empirical escape, or bridge preservation",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
