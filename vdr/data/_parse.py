"""Decimal and scientific notation string to VDR conversion.

Each function counts decimal places and builds num/den from integers.
No float intermediate at any stage.
"""

import sys
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(10000)

from vdr.core import VDR

def parse_decimal(s: str) -> VDR:
    """Convert a decimal string to VDR.

    Handles positive and negative values with arbitrary decimal places.
    "0.23122" becomes VDR(23122, 100000).
    "-1.912245764926" becomes VDR(-1912245764926, 1000000000000).
    "299792458" becomes VDR(299792458, 1).
    """
    s = s.strip()
    negative = False
    if s.startswith("-"):
        negative = True
        s = s[1:]

    if "e" in s or "E" in s:
        return _parse_sci(s, negative)

    if "." in s:
        integer_part, frac_part = s.split(".", 1)
        frac_digits = len(frac_part)
        combined = integer_part + frac_part
        combined = combined.lstrip("0") or "0"
        num = int(combined)
        den = 10 ** frac_digits
    else:
        num = int(s)
        den = 1

    if negative:
        num = -num

    return VDR(num, den)


def _parse_sci(s: str, negative: bool) -> VDR:
    """Handle scientific notation like '6.104e-10' or '5.391247e-44'.

    Split at e/E, parse mantissa as decimal, then adjust den by exponent.
    """
    sep = "e" if "e" in s else "E"
    mantissa_str, exp_str = s.split(sep, 1)
    exp = int(exp_str)

    if "." in mantissa_str:
        integer_part, frac_part = mantissa_str.split(".", 1)
        frac_digits = len(frac_part)
        combined = integer_part + frac_part
        combined = combined.lstrip("0") or "0"
        num = int(combined)
        base_den_exp = frac_digits
    else:
        num = int(mantissa_str)
        base_den_exp = 0

    # effective = num / 10^base_den_exp * 10^exp
    # = num / 10^(base_den_exp - exp)
    total_exp = base_den_exp - exp

    if total_exp >= 0:
        den = 10 ** total_exp
    else:
        num = num * (10 ** (-total_exp))
        den = 1

    if negative:
        num = -num

    return VDR(num, den)


def parse_fraction_dict(d: dict) -> VDR:
    """Convert {"_type": "Fraction", "num": "41", "den": "10"} to VDR(41, 10)."""
    return VDR(int(d["num"]), int(d["den"]))


def parse_integer(n: int) -> VDR:
    """Convert a plain integer to VDR(n, 1)."""
    return VDR(n, 1)

