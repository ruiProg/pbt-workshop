# -----------------------------------------------------------------------
# Hypothesis state machine for testing the shopping cart
#
# Pedro Vasconcelos, 2026
# ----------------------------------------------------------------------

from hypothesis import assume
from hypothesis import strategies as st
from hypothesis.stateful import RuleBasedStateMachine, initialize, precondition, rule

from shopping_cart import ShoppingCart


class ShoppingCartMachine(RuleBasedStateMachine):
    #
    # Strategies for items, prices and dictionaries of prices
    #
    all_items = "ABCDEF"
    items = st.text(alphabet=all_items, min_size=1, max_size=1)
    price_values = st.integers(min_value=1, max_value=9999)
    price_dicts = st.dictionaries(items, price_values, min_size=len(all_items), max_size=len(all_items))

    def __init__(self) -> None:
        super().__init__()
        self.prices = {}  # empty price dictionary
        self.cart = ShoppingCart({})
        self.saved_cart = None
        self.saved_subtotal = None

    # @initialize rules run before any other rule;
    # we use this setup item prices using a strategy
    @initialize(price_dict=price_dicts)
    def start(self, price_dict: dict[str, int]) -> None:
        self.prices = price_dict
        self.cart = ShoppingCart(price_dict)

    @rule(item=items)
    def add(self, item: str) -> None:
        total_before = self.cart.get_subtotal()
        self.cart.add(item)
        total_after = self.cart.get_subtotal()
        assert total_after == total_before + self.prices[item]

    @rule(item=items)
    def remove(self, item: str) -> None:
        assume(item in self.cart)
        total_before = self.cart.get_subtotal()
        self.cart.remove(item)
        total_after = self.cart.get_subtotal()
        assert total_after == total_before - self.prices[item]

    @rule()
    def save(self) -> None:
        self.saved_cart = self.cart.save()
        self.saved_subtotal = self.cart.get_subtotal()

    @precondition(lambda self: self.saved_cart is not None)
    @rule()
    def load(self) -> None:
        assert self.saved_cart is not None  # check necessary to satisfy pyrefly type check
        self.cart.load(self.saved_cart)
        assert self.cart.get_subtotal() == self.saved_subtotal


TestShoppingCart = ShoppingCartMachine.TestCase
