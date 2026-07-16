import streamlit as st
from datetime import datetime
from typing import Dict, Any, Tuple
from utils.database import read_json, write_json, USERS_FILE
from utils.security import hash_password, verify_password
from utils.validators import (
    is_username_unique, 
    is_email_unique, 
    validate_email, 
    validate_password_strength
)

def login_user(username_input: str, password_input: str) -> bool:
    """
    Checks username and password. If valid, stores user details in session state.
    """
    if not username_input or not password_input:
        return False
        
    users = read_json(USERS_FILE)
    cleaned_username = username_input.strip().lower()
    
    for user in users:
        if user.get("username", "").strip().lower() == cleaned_username:
            if verify_password(password_input, user.get("password", "")):
                # Store user object excluding the password hash for safety
                session_user = {
                    "name": user.get("fullname", "User"),
                    "username": user.get("username", ""),
                    "email": user.get("email", ""),
                    "joined_date": user.get("created_at", "")[:10]  # Just YYYY-MM-DD
                }
                st.session_state["user"] = session_user
                st.session_state["logged_in"] = True
                return True
    return False

def logout_user() -> None:
    """
    Clears the login session states.
    """
    st.session_state["user"] = None
    st.session_state["logged_in"] = False
    st.rerun()

def register_user(
    fullname: str, 
    username: str, 
    email: str, 
    password: str, 
    confirm_password: str
) -> Tuple[bool, str]:
    """
    Validates input variables, hashes password, saves new user in JSON database.
    """
    # 1. Clean Inputs
    fullname = fullname.strip()
    username = username.strip()
    email = email.strip()
    
    if not fullname or not username or not email or not password:
        return False, "All fields are required."
        
    if password != confirm_password:
        return False, "Passwords do not match."
        
    # 2. Field Validations
    if not validate_email(email):
        return False, "Invalid email address format."
        
    is_strong, strength_message = validate_password_strength(password)
    if not is_strong:
        return False, strength_message
        
    # 3. Check uniqueness in users.json
    users = read_json(USERS_FILE)
    if not is_username_unique(username, users):
        return False, "Username is already taken. Please choose another."
        
    if not is_email_unique(email, users):
        return False, "Email address is already registered."
        
    # 4. Hash and save
    try:
        hashed = hash_password(password)
        new_user = {
            "fullname": fullname,
            "username": username,
            "email": email,
            "password": hashed,
            "created_at": datetime.now().isoformat()
        }
        users.append(new_user)
        write_json(USERS_FILE, users)
        return True, "Registration successful! Proceed to Login."
    except Exception as e:
        return False, f"Failed to register user: {str(e)}"
