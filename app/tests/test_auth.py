from app.auth.auth import get_password_hash, verify_password, create_access_token


def test_password_hash_and_verify():
    pw = "supersecret"
    h = get_password_hash(pw)
    assert verify_password(pw, h)


def test_create_token():
    token = create_access_token({"sub": "tester"})
    assert isinstance(token, str)
