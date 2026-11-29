"""Directed-decimal certificate for a finite-n CW radial Jacobian step.

At n=500 this certifies the exact finite Curie--Weiss shell sums for the
fixed-bit event S^2>n, input beta=0.85, and canonical ridge lambda=1.5.
It proves a forward population step and a radial Jacobian strictly above one.
It is a local finite-n statement, not a multiround learning theorem.
"""
from __future__ import annotations

from decimal import Decimal, ROUND_CEILING
from math import comb
import json
from pathlib import Path

from certify_gaussian_cycle import I, ONE, ZERO


N = 500
D = N * (N - 1) // 2
LAMBDA_TWICE = Decimal(3)  # 2 lambda, lambda=3/2


def exp_minus(x: I) -> I:
    """Enclose exp(-x), x>=0, by scaling and alternating Taylor bounds."""
    if x.lo < 0:
        raise ValueError("exp_minus expects a nonnegative interval")
    if x.hi == 0:
        return I(ONE, ONE)
    # Add one beyond the ceiling so directed division cannot widen the
    # scaled upper endpoint past 1 when x.hi is exactly integral.
    m = max(int(x.hi.to_integral_value(rounding=ROUND_CEILING)) + 1, 1)
    y = x / m
    if y.hi > 1:
        raise ArithmeticError("scaling failed to put the argument in [0,1]")
    # For 0<=y<=1 the alternating exponential series has decreasing terms.
    term = I(ONE, ONE)
    partial = term
    for k in range(1, 61):
        term = term * y / k
        partial = partial - term if k % 2 else partial + term
    # The 60th partial sum is an upper bound; subtract the next term for
    # a lower bound. All operations use directed rounding.
    next_term = term * y / 61
    small = I((partial - next_term).lo, partial.hi)
    result = I(ONE, ONE)
    base = small
    power = m
    while power:
        if power & 1:
            result = result * base
        power >>= 1
        if power:
            base = base * base
    return result


def shell_moments(beta: I, accepted_only: bool) -> tuple[I, I]:
    """Enclose E[X] and Var(X), X=(S^2-n)/(n(n-1))."""
    sw = I(ZERO, ZERO)
    sx = I(ZERO, ZERO)
    sx2 = I(ZERO, ZERO)
    for k in range(N + 1):
        s = 2 * k - N
        s2 = s * s
        if accepted_only and s2 <= N:
            continue
        # The common exp(beta*N/2) factor is omitted. Relative log weight is
        # -beta*(N^2-S^2)/(2N), which is nonpositive for beta>=0.
        gap = I(Decimal(N * N - s2), Decimal(N * N - s2))
        q = beta * gap / (2 * N)
        weight = I(Decimal(comb(N, k)), Decimal(comb(N, k))) * exp_minus(q)
        xval = I(Decimal(s2 - N), Decimal(s2 - N)) / (N * (N - 1))
        sw = sw + weight
        sx = sx + weight * xval
        sx2 = sx2 + weight * xval * xval
    mean = sx / sw
    variance = sx2 / sw - mean * mean
    if variance.lo < 0 and variance.hi >= 0:
        variance = I(ZERO, variance.hi)
    return mean, variance


def residual(beta_out: I, accepted_mean: I) -> I:
    mean, _ = shell_moments(beta_out, False)
    return mean + LAMBDA_TWICE * beta_out / N - accepted_mean


def main() -> None:
    beta_in = I(Decimal("0.85"), Decimal("0.85"))
    accepted_mean, accepted_variance = shell_moments(beta_in, True)

    # A preselected rational bracket around the exploratory root. The two
    # directed residual signs certify that the unique output root lies inside.
    beta_lo = Decimal("0.85388030")
    beta_hi = Decimal("0.85388040")
    lo_res = residual(I(beta_lo, beta_lo), accepted_mean)
    hi_res = residual(I(beta_hi, beta_hi), accepted_mean)
    assert lo_res.hi < 0 < hi_res.lo

    _, output_variance = shell_moments(I(beta_lo, beta_hi), False)
    numerator = Decimal(D) * accepted_variance
    denominator = Decimal(D) * output_variance + LAMBDA_TWICE
    jacobian = numerator / denominator
    assert jacobian.lo > ONE

    result = {
        "scope": "directed-decimal certificate for exact finite-n Curie-Weiss shell sums",
        "n": N,
        "event": "S^2>n",
        "input_beta": beta_in.text(16),
        "ridge": "1.5",
        "output_beta_bracket": f"[{beta_lo},{beta_hi}]",
        "root_residual_at_lower": lo_res.text(18),
        "root_residual_at_upper": hi_res.text(18),
        "accepted_mean_X": accepted_mean.text(18),
        "accepted_variance_X": accepted_variance.text(18),
        "output_variance_X_on_root_bracket": output_variance.text(18),
        "radial_jacobian": jacobian.text(24),
        "forward_step": beta_lo > beta_in.hi,
        "strict_radial_expansion": jacobian.lo > ONE,
        "scope_limit": "one population step only; no multiround empirical learning claim",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
