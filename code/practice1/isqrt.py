# -------------------------------------------------------
# Example: an integer square root function
#
# Pedro Vasconcelos, 2025
# -------------------------------------------------------
import math


def isqrt(n: int) -> int:
    return int(math.sqrt(n))


# faulty implementation. Replace with this to see counter-example you get
# def isqrt(n: int) -> int:
#     if n > 1_000 and n < 2_000:
#         return n // 2
#     else:
#         return int(math.sqrt(n))
