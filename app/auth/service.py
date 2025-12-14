class User:
    def __init__(self, user_id: int, email: str):
        self.id = user_id
        self.email = email


_users = {}
_next_id = 1


def register_user(email: str, password: str):
    global _next_id

    if email in _users:
        raise ValueError("User already exists")

    user = User(user_id=_next_id, email=email)
    _users[email] = user
    _next_id += 1

    return user


class User:
    def __init__(self, user_id: int, email: str):
        self.id = user_id
        self.email = email


_users = {}
_next_id = 1


def register_user(email: str, password: str):
    global _next_id

    if email in _users:
        raise ValueError("User already exists")

    user = User(user_id=_next_id, email=email)
    _users[email] = {
        "user": user,
        "password": password,  # plain for now (will hash later)
    }
    _next_id += 1

    return user


def login_user(email: str, password: str):
    if email not in _users:
        raise ValueError("User does not exist")

    stored = _users[email]

    if stored["password"] != password:
        raise ValueError("Invalid credentials")

    return stored["user"]
