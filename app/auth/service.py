from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")



class User:
    def __init__(self, user_id: int, email: str):
        self.id = user_id
        self.email = email


class UserRecord:
    def __init__(self, user: User, password_hash: str):
        self.user = user
        self.password_hash = password_hash


_users = {}
_next_id = 1


def _hash_password(password: str) -> str:
    return pwd_context.hash(password)


def _verify_password(password: str, hashed_password: str) -> bool:
    return pwd_context.verify(password, hashed_password)


def register_user(email: str, password: str):
    global _next_id

    if email in _users:
        raise ValueError("User already exists")

    user = User(user_id=_next_id, email=email)
    password_hash = _hash_password(password)

    _users[email] = UserRecord(user=user, password_hash=password_hash)
    _next_id += 1

    return user


def login_user(email: str, password: str):
    if email not in _users:
        raise ValueError("User does not exist")

    record = _users[email]

    if not _verify_password(password, record.password_hash):
        raise ValueError("Invalid credentials")

    return record.user
