class User:
    def __init__(self, email: str):
        self.id = 1
        self.email = email


def register_user(email: str, password: str):
    return User(email=email)
