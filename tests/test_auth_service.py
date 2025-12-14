import pytest
from app.auth.service import register_user


def test_register_user_creates_new_user():
    user = register_user(
        email="test@example.com",
        password="password123"
    )

    assert user.email == "test@example.com"
    assert user.id is not None

import pytest
from app.auth.service import register_user


def test_register_user_creates_new_user():
    user = register_user(
        email="test@example.com",
        password="password123"
    )

    assert user.email == "test@example.com"
    assert user.id is not None


def test_register_user_fails_for_duplicate_email():
    register_user(
        email="duplicate@example.com",
        password="password123"
    )

    with pytest.raises(ValueError):
        register_user(
            email="duplicate@example.com",
            password="password123"
        )


from app.auth.service import register_user, login_user
def test_login_user_success():
    register_user(
        email="login@example.com",
        password="password123"
    )

    user = login_user(
        email="login@example.com",
        password="password123"
    )

    assert user.email == "login@example.com"


def test_login_fails_for_non_existing_user():
    import pytest
    with pytest.raises(ValueError):
        login_user(
            email="nouser@example.com",
            password="password123"
        )
