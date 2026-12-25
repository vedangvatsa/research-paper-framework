"""Explicit decimal display rounding, separate from scoring and stored values."""

from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction


def rounded(value, places=2):
    if isinstance(value, Fraction):
        number = Decimal(value.numerator) / Decimal(value.denominator)
    else:
        number = Decimal(str(value))
    if not number.is_finite():
        raise ValueError("Only finite observed statistics may be displayed")
    result = number.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
    return format(result, f".{places}f")
