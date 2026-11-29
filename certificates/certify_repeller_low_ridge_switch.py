"""Directed-interval certificate for lowering the ridge at beta=0.85.

At n=500, for A={S^2>n}, this certifies that the population M-projection
from the symmetric beta=.85 state moves forward when the canonical ridge is
lowered to 1/n. This is a one-step population switch, not a trajectory or
learning theorem.
"""
from __future__ import annotations

import json
from decimal import Decimal
from pathlib import Path

from certify_finite_n_radial_expansion import N, shell_moments
from certify_gaussian_cycle import I


def residual(beta_out: I, accepted_mean: I, ridge: I) -> I:
    output_mean, _ = shell_moments(beta_out, accepted_only=False)
    return output_mean + 2 * ridge * beta_out / N - accepted_mean


def main() -> None:
    beta_in = I(Decimal("0.85"), Decimal("0.85"))
    ridge = I(Decimal(1) / Decimal(N), Decimal(1) / Decimal(N))
    accepted_mean, _ = shell_moments(beta_in, accepted_only=True)

    beta_lo = Decimal("0.903")
    beta_hi = Decimal("0.904")
    lower_residual = residual(I(beta_lo, beta_lo), accepted_mean, ridge)
    upper_residual = residual(I(beta_hi, beta_hi), accepted_mean, ridge)
    assert lower_residual.hi < 0 < upper_residual.lo

    result = {
        "scope": "directed-decimal finite-n one-step population ridge switch",
        "n": N,
        "event": "S^2>n",
        "input_beta": beta_in.text(16),
        "canonical_ridge": "1/n",
        "output_beta_bracket": f"[{beta_lo},{beta_hi}]",
        "residual_at_lower": lower_residual.text(24),
        "residual_at_upper": upper_residual.text(24),
        "forward_population_step": beta_lo > beta_in.hi,
        "limiting_gaussian_output_beta": "0.893648464863451090403432...",
        "scope_limit": (
            "does not certify empirical tracking, multi-round critical-window "
            "entry, endpoint learning, or bridge survival"
        ),
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
