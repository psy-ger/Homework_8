class UserManager:
    def __init__(self):
        self._users = {}

    def add_user(self, name: str, age: int):
        self._users[name] = age

    def remove_user(self, name: str):
        if name in self._users:
            del self._users[name]

    def get_all_users(self) -> list:
        return list(self._users.items())
