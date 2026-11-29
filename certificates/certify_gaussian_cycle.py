"""Directed-decimal enclosure for the limiting Gaussian-cycle gain.

This certifies positivity of the *limiting Gaussian expression* only; the
subcritical Curie--Weiss convergence needed to transfer it to finite n is a
separate analytic step (see prop:critical_warmup / research notes).
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR
import json
from pathlib import Path


PREC = 70
DOWN = Context(prec=PREC, rounding=ROUND_FLOOR)
UP = Context(prec=PREC, rounding=ROUND_CEILING)
ZERO, ONE, TWO, THREE = map(Decimal, ("0", "1", "2", "3"))


@dataclass(frozen=True)
class I:
    lo: Decimal
    hi: Decimal

    def __add__(self, other: "I | Decimal | int") -> "I":
        other = as_i(other)
        return I(DOWN.add(self.lo, other.lo), UP.add(self.hi, other.hi))

    __radd__ = __add__

    def __neg__(self) -> "I":
        return I(-self.hi, -self.lo)

    def __sub__(self, other: "I | Decimal | int") -> "I":
        return self + (-as_i(other))

    def __rsub__(self, other: "I | Decimal | int") -> "I":
        return as_i(other) - self

    def __mul__(self, other: "I | Decimal | int") -> "I":
        other = as_i(other)
        lows = [DOWN.multiply(a, b) for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        highs = [UP.multiply(a, b) for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return I(min(lows), max(highs))

    __rmul__ = __mul__

    def reciprocal(self) -> "I":
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError("interval crosses zero")
        vals_lo = [DOWN.divide(ONE, self.lo), DOWN.divide(ONE, self.hi)]
        vals_hi = [UP.divide(ONE, self.lo), UP.divide(ONE, self.hi)]
        return I(min(vals_lo), max(vals_hi))

    def __truediv__(self, other: "I | Decimal | int") -> "I":
        return self * as_i(other).reciprocal()

    def __rtruediv__(self, other: "I | Decimal | int") -> "I":
        return as_i(other) * self.reciprocal()

    def sqrt(self) -> "I":
        if self.lo < 0:
            raise ValueError("sqrt of negative interval")
        return I(DOWN.sqrt(self.lo), UP.sqrt(self.hi))

    def exp(self) -> "I":
        return I(DOWN.exp(self.lo), UP.exp(self.hi))

    def cube(self) -> "I":
        return self * self * self

    def text(self, digits: int = 18) -> str:
        q = Decimal(1).scaleb(-digits)
        lo = self.lo.quantize(q, rounding=ROUND_FLOOR)
        hi = self.hi.quantize(q, rounding=ROUND_CEILING)
        return f"[{lo}, {hi}]"


def as_i(x: I | Decimal | int) -> I:
    if isinstance(x, I):
        return x
    x = Decimal(x)
    return I(x, x)


def arctan_rational(num: int, den: int, terms: int = 80) -> I:
    """Enclose atan(num/den) by the alternating rational Taylor series."""
    x = I(DOWN.divide(Decimal(num), Decimal(den)),
          UP.divide(Decimal(num), Decimal(den)))
    power = x
    total = I(ZERO, ZERO)
    for k in range(terms):
        term = power / (2 * k + 1)
        total = total + term if k % 2 == 0 else total - term
        power = power * x * x
    next_term = power / (2 * terms + 1)
    # For 0 < x < 1 the alternating remainder has the next term's sign
    # and magnitude at most that term.
    if terms % 2 == 0:
        return I(total.lo, (total + next_term).hi)
    return I((total - next_term).lo, total.hi)


# Machin's identity and the alternating-series remainder give a rationally
# reproducible enclosure, rather than relying on an unproved decimal pi input.
PI = 16 * arctan_rational(1, 5) - 4 * arctan_rational(1, 239)


def erf_interval(x: I) -> I:
    """Taylor enclosure; for 0<=x<1 terms alternate and decrease."""
    if not (ZERO <= x.lo <= x.hi < ONE):
        raise ValueError("series range not certified")
    term_power = x
    total = I(ZERO, ZERO)
    factorial = 1
    for k in range(60):
        if k:
            term_power = term_power * x * x
            factorial *= k
        term = term_power / (factorial * (2 * k + 1))
        total = total + term if k % 2 == 0 else total - term
    # The next term has positive sign (index 60); the alternating remainder
    # lies between zero and that term.
    term_power = term_power * x * x
    factorial *= 60
    next_term = term_power / (factorial * 121)
    series = I(total.lo, (total + next_term).hi)
    return (TWO / PI.sqrt()) * series


def normal_tail_ratio(a: I) -> I:
    x = a / TWO.sqrt()
    qbar = (ONE - erf_interval(x)) / TWO
    phi = (-(a * a) / TWO).exp() / (TWO * PI).sqrt()
    return phi / qbar


def accepted_energy_and_mode(beta: I) -> tuple[I, I, I]:
    v = ONE / (ONE - beta)
    a = (ONE - beta).sqrt()
    ratio = normal_tail_ratio(a)
    m2 = ONE + a * ratio
    m4 = THREE + (a.cube() + THREE * a) * ratio
    accepted_mean = v * m2 - ONE
    pair_trivial_q = (v * v) * (m4 - m2 * m2) / TWO
    return accepted_mean, pair_trivial_q, v


def unregularized_step(beta: I) -> I:
    h, _, _ = accepted_energy_and_mode(beta)
    return ONE - ONE / (ONE + h)


def main() -> None:
    beta0 = I(Decimal("0.85"), Decimal("0.85"))
    beta1 = unregularized_step(beta0)
    beta2 = unregularized_step(beta1)
    h2, q2, _ = accepted_energy_and_mode(beta2)
    _, q0, v0 = accepted_energy_and_mode(beta0)
    _, q1, v1 = accepted_energy_and_mode(beta1)
    _, _, v2 = accepted_energy_and_mode(beta2)
    reset = (h2 - (v0 - ONE)) / (TWO * beta0)
    factors = [q0 / (v1 * v1), q1 / (v2 * v2), q2 / (v0 * v0 + TWO * reset)]
    gain = factors[0] * factors[1] * factors[2]
    out = {
        "scope": "directed-decimal enclosure for the Gaussian limit only; pi enclosed by Machin's identity",
        "beta1": beta1.text(),
        "beta2": beta2.text(),
        "reset_ridge": reset.text(),
        "pair_trivial_factors": [x.text() for x in factors],
        "cycle_gain": gain.text(),
        "strictly_expanding": gain.lo > ONE,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
