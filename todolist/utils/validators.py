import re
from typing import List, Dict, Any, Tuple

def validate_email(email: str) -> bool:
    """
    Validates the format of an email address using regex.
    """
    if not email:
        return False
    # Standard email validation regex
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))

def validate_password_strength(password: str) -> Tuple[bool, str]:
    """
    Validates a password against complexity requirements:
    - Minimum 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one number
    - At least one special character
    Returns (True, "Success") or (False, "Reason for failure").
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter."
    if not re.search(r"[a-z]", password):
        return False, "Password must contain at least one lowercase letter."
    if not re.search(r"\d", password):
        return False, "Password must contain at least one number."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False, "Password must contain at least one special character."
    
    return True, "Strong password"

def is_username_unique(username: str, existing_users: List[Dict[str, Any]]) -> bool:
    """
    Checks if a username is unique (case-insensitive check).
    """
    cleaned_username = username.strip().lower()
    for user in existing_users:
        if user.get("username", "").strip().lower() == cleaned_username:
            return False
    return True

def is_email_unique(email: str, existing_users: List[Dict[str, Any]]) -> bool:
    """
    Checks if an email is unique (case-insensitive check).
    """
    cleaned_email = email.strip().lower()
    for user in existing_users:
        if user.get("email", "").strip().lower() == cleaned_email:
            return False
    return True
