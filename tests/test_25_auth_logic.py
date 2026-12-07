"""Tests for auth_logic — pure logic, no Tk."""
import pytest


class TestHashPassword:
    def test_hash_deterministic(self):
        from modules.auth_logic import hash_password
        salt = "abc123"
        h1 = hash_password("secret", salt)
        h2 = hash_password("secret", salt)
        assert h1 == h2
        assert len(h1) == 64  # SHA-256 hex

    def test_hash_different_salt(self):
        from modules.auth_logic import hash_password
        assert hash_password("secret", "a") != hash_password("secret", "b")


class TestGenerateSalt:
    def test_salt_unique(self):
        from modules.auth_logic import generate_salt
        s1 = generate_salt()
        s2 = generate_salt()
        assert s1 != s2
        assert len(s1) == 32


class TestValidateUsername:
    def test_valid(self):
        from modules.auth_logic import validate_username
        assert validate_username("admin") == "admin"
        assert validate_username("  user_1  ") == "user_1"

    def test_empty(self):
        from modules.auth_logic import validate_username
        with pytest.raises(ValueError, match="required"):
            validate_username("")

    def test_too_short(self):
        from modules.auth_logic import validate_username
        with pytest.raises(ValueError, match="at least 3"):
            validate_username("ab")

    def test_too_long(self):
        from modules.auth_logic import validate_username
        with pytest.raises(ValueError, match="at most 50"):
            validate_username("a" * 51)

    def test_invalid_chars(self):
        from modules.auth_logic import validate_username
        with pytest.raises(ValueError, match="letters, numbers, underscore only"):
            validate_username("admin@123")


class TestValidatePassword:
    def test_valid(self):
        from modules.auth_logic import validate_password
        assert validate_password("secret123") == "secret123"

    def test_empty(self):
        from modules.auth_logic import validate_password
        with pytest.raises(ValueError, match="required"):
            validate_password("")

    def test_too_short(self):
        from modules.auth_logic import validate_password
        with pytest.raises(ValueError, match="at least 6"):
            validate_password("abc")


class TestVerifyPassword:
    def test_correct(self):
        from modules.auth_logic import hash_password, verify_password
        salt = "salt123"
        h = hash_password("mypassword", salt)
        assert verify_password("mypassword", salt, h) is True

    def test_wrong(self):
        from modules.auth_logic import hash_password, verify_password
        salt = "salt123"
        h = hash_password("mypassword", salt)
        assert verify_password("otherpassword", salt, h) is False