import pytest
from user_manager import UserManager


@pytest.fixture
def user_manager():
    um = UserManager()
    um.add_user("Alice", 30)
    um.add_user("Bob", 25)
    return um


def test_add_user(user_manager):
    user_manager.add_user("Charlie", 40)
    users = dict(user_manager.get_all_users())
    assert "Charlie" in users
    assert users["Charlie"] == 40


def test_remove_user(user_manager):
    user_manager.remove_user("Alice")
    users = dict(user_manager.get_all_users())
    assert "Alice" not in users
    assert "Bob" in users


def test_get_all_users(user_manager):
    users = dict(user_manager.get_all_users())
    assert users == {"Alice": 30, "Bob": 25}


@pytest.mark.skipif(len(UserManager().get_all_users()) < 3, reason="Less than three users")
def test_skip_if_less_than_three():
    um = UserManager()
    um.add_user("A", 1)
    um.add_user("B", 2)
    # Only two users, should skip
    assert False, "Should be skipped if less than three users"
