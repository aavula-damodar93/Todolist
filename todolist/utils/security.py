import bcrypt

def hash_password(password: str) -> str:
    """
    Hashes a plain text password using bcrypt and returns a UTF-8 string.
    """
    if not password:
        raise ValueError("Password cannot be empty")
    salt = bcrypt.gensalt(rounds=12)
    hashed_bytes = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed_bytes.decode("utf-8")

def verify_password(password: str, hashed_password: str) -> bool:
    """
    Verifies a plain text password against a bcrypt hashed password string.
    """
    if not password or not hashed_password:
        return False
    try:
        password_bytes = password.encode("utf-8")
        hashed_bytes = hashed_password.encode("utf-8")
        return bcrypt.checkpw(password_bytes, hashed_bytes)
    except Exception as e:
        print(f"Password verification error: {e}")
        return False
