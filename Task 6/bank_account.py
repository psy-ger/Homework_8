class BankAccount:
    def __init__(self):
        self._balance = 0.0

    def deposit(self, amount: float):
        if amount < 0:
            raise ValueError("Amount must be non-negative")
        self._balance += amount

    def withdraw(self, amount: float):
        if amount < 0:
            raise ValueError("Amount must be non-negative")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

    def get_balance(self) -> float:
        return self._balance
