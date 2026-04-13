# ------------------------------------------------------------------
# State machine testing the UserDB class
#
# Pedro Vasconcelos, 2025
# ------------------------------------------------------------------
from hypothesis import assume
from hypothesis import strategies as st
from hypothesis.stateful import RuleBasedStateMachine, precondition, rule

from userdb import UserDB

# For faster testing
# settings.register_profile("fast", max_examples=50, stateful_step_count=20)
# settings.load_profile("fast")


class UserDBStateMachine(RuleBasedStateMachine):
    users = st.integers(min_value=1, max_value=10)
    emails = st.emails()

    def __init__(self) -> None:
        super().__init__()
        self.db = UserDB()  # start with an empty DB and model
        self.model = []

    def teardown(self) -> None:
        self.db.close()

    @rule(user=users, email=emails)
    def add(self, user: int, email: str) -> None:
        # update the implementation
        self.db.add(user, email)
        # update the mode
        if (user, email) not in self.model:
            self.model.append((user, email))

    @rule(user=users)
    def get(self, user: int) -> None:
        # query the implementation
        answer = self.db.get(user)
        # query the model
        expect = [email for (other, email) in self.model if other == user]
        # postcondition
        assert sorted(answer) == sorted(expect)

    @precondition(lambda self: self.model != [])
    @rule(user=users, email=emails)
    def remove(self, user: int, email: str) -> None:
        # precondition
        assume((user, email) in self.model)
        # update the implementation
        self.db.remove(user, email)
        # update the model
        self.model.remove((user, email))

    @rule(user=users)
    def delete(self, user: int) -> None:
        # update the implementation
        self.db.delete(user)
        # update the model
        self.model = [(other, email) for (other, email) in self.model if other != user]


Test = UserDBStateMachine.TestCase
