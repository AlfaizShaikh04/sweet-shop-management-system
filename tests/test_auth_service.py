def test_register_user_fails_for_duplicate_email():
    register_user(
        email="duplicate@example.com",
        password="password123"
    )

    import pytest
    with pytest.raises(ValueError):
        register_user(
            email="duplicate@example.com",
            password="password123"
        )
