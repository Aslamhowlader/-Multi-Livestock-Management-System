"""Authentication pure logic — testable without Tk."""
import hashlib
import hmac
import re
import secrets


def hash_password(password: str, salt: str) -> str:
    return hmac.new(salt.encode(), password.encode(), hashlib.sha256).hexdigest()


def generate_salt() -> str:
    return secrets.token_hex(16)


def validate_username(username: str) -> str:
    username = (username or "").strip()
    if not username:
        raise ValueError("Username is required.")
    if len(username) < 3:
        raise ValueError("Username must be at least 3 characters.")
    if len(username) > 50:
        raise ValueError("Username must be at most 50 characters.")
    if not re.match(r"^[A-Za-z0-9_]+$", username):
        raise ValueError("Username: letters, numbers, underscore only.")
    return username


def validate_password(password: str) -> str:
    if not password:
        raise ValueError("Password is required.")
    if len(password) < 6:
        raise ValueError("Password must be at least 6 characters.")
    if len(password) > 128:
        raise ValueError("Password must be at most 128 characters.")
    return password


def verify_password(password: str, salt: str, stored_hash: str) -> bool:
    if not password or not salt or not stored_hash:
        return False
    return hmac.compare_digest(hash_password(password, salt), stored_hash)