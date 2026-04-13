# -------------------------------------------------------------
# Hypothesis round-trip property for employee encoding/decoding
#
# Pedro Vasconcelos, 2025
# -------------------------------------------------------------

from datetime import date

from hypothesis import given
from hypothesis import strategies as st

from employee import Employee, decode, encode, naive_decode, naive_encode

ids = st.integers(min_value=1, max_value=100)
names = st.text(min_size=1)  # avoid empty names
starts = st.dates(min_value=date(2000, 1, 1), max_value=date(2025, 1, 1))
notes = st.text()
rows = st.tuples(ids, names, starts, notes)
tables = st.lists(rows, min_size=1)  # avoid empty tables


@given(tables)
def test_csv_round_trip(table: list[Employee]) -> None:
    assert decode(encode(table)) == table


@given(tables)
def test_csv_naive_round_trip(table: list[Employee]) -> None:
    assert naive_decode(naive_encode(table)) == table
