# -------------------------------------------------------
# Example of testing an integer square root function
#
# Run this with
# pytest test_isqrt.py
#
# Pedro Vasconcelos, 2025
# -------------------------------------------------------
from hypothesis import given
from hypothesis import strategies as st

from isqrt import isqrt

# -----------------------------------------------------
# unit tests
# ----------------------------------------------------


def test_isqrt_unit() -> None:
    assert isqrt(0) == 0
    assert isqrt(2) == 1
    assert isqrt(4) == 2
    assert isqrt(5) == 2
    assert isqrt(9) == 3


# ---------------------------------------------------
# property tests
# ---------------------------------------------------


@given(st.integers(min_value=0, max_value=100_000))
def test_isqrt_prop(n: int) -> None:
    r = isqrt(n)
    assert r**2 <= n and (r + 1) ** 2 > n
