import pytest
from app.auth.service import register_user


def test_register_user_creates_new_user():
    user = register_user(
        email="test@example.com",
        password="password123"
    )

    assert user.email == "test@example.com"
    assert user.id is not None
