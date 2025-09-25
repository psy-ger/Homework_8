import pytest
from unittest.mock import patch, Mock
from bank_account import BankAccount


@pytest.fixture
def account():
    acc = BankAccount()
    acc.deposit(100.0)
    return acc


@pytest.mark.parametrize("amount", [50, 25.5, 0])
def test_deposit(account, amount):
    start_balance = account.get_balance()
    account.deposit(amount)
    assert account.get_balance() == start_balance + amount


@pytest.mark.parametrize("amount", [50, 100])
def test_withdraw(account, amount):
    start_balance = account.get_balance()
    account.withdraw(amount)
    assert account.get_balance() == start_balance - amount


@pytest.mark.skipif(BankAccount().get_balance() == 0, reason="Account is empty")
def test_withdraw_skip_on_empty():
    acc = BankAccount()
    with pytest.raises(ValueError):
        acc.withdraw(10)


@patch('bank_account.BankAccount.get_balance')
def test_get_balance_mocked(mock_get_balance, account):
    mock_get_balance.return_value = 999.99
    assert account.get_balance() == 999.99
