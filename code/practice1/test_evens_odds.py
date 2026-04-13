from hypothesis import given
from hypothesis import strategies as st

# a strategy for even integers
evens = st.integers().map(lambda x: 2 * x)

# a strategy for odd integers
odds = st.integers().map(lambda x: 2 * x + 1)


@given(odds, odds)
def test_add_odd_numbers(x: int, y: int) -> None:
    assert (x + y) % 2 == 0  # check that the sum is even


@given(evens, evens)
def test_add_even_numbers(x: int, y: int) -> None:
    assert isinstance(x + y, int)


@given(evens, odds)
def test_add_even_and_odd_numbers(x: int, y: int) -> None:
    assert (x + y) % 2 == 1


@given(st.integers(), st.integers())
def test_commutative_addition(x: int, y: int) -> None:
    assert x + y == y + x


@given(st.integers(), st.integers(), st.integers())
def test_associative_integer_addition(x: int, y: int, z: int) -> None:
    left = (x + y) + z
    right = x + (y + z)
    assert left == right


@given(st.floats(), st.floats(), st.floats())
def test_associative_float_addition(x: float, y: float, z: float) -> None:
    left = (x + y) + z
    right = x + (y + z)
    assert left == right
