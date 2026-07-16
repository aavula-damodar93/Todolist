import streamlit as st
import os
from auth.auth_utils import register_user

def register_view() -> None:
    """
    Renders the Register page view.
    """
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    logo_path = os.path.join(base_dir, "assets", "logo.png")

    st.markdown("<div style='text-align: center; margin-top: 1.5rem;'>", unsafe_allow_html=True)
    if os.path.exists(logo_path):
        st.image(logo_path, width=80)
    st.markdown(
        """
        <h1 style='font-size: 2rem; font-weight: 800; color: #2563EB; margin-bottom: 0.25rem;'>TaskFlow Pro</h1>
        <p style='color: #64748B; font-size: 0.95rem; margin-bottom: 1rem;'>Create your workspace account</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    with st.form("register_form", clear_on_submit=False):
        st.markdown("<h3 style='text-align: center; margin-top: 0; color: #1E293B;'>Registration Form</h3>", unsafe_allow_html=True)
        
        fullname = st.text_input("Full Name", placeholder="e.g. John Doe", key="reg_fullname")
        username = st.text_input("Username", placeholder="Choose a unique username", key="reg_username")
        email = st.text_input("Email", placeholder="e.g. john@example.com", key="reg_email")
        
        col1, col2 = st.columns(2)
        with col1:
            password = st.text_input("Password", type="password", placeholder="Password", key="reg_password")
        with col2:
            confirm_pwd = st.text_input("Confirm Password", type="password", placeholder="Confirm Password", key="reg_confirm_password")
            
        st.markdown(
            """
            <div style='font-size: 0.75rem; color: #64748B; margin-bottom: 10px; line-height: 1.3;'>
                ⚙️ <b>Password Requirements:</b><br>
                • Minimum 8 characters<br>
                • At least one uppercase & lowercase letter<br>
                • At least one number & special character (!@#$%^&*, etc.)
            </div>
            """,
            unsafe_allow_html=True
        )
        
        submit_btn = st.form_submit_button("Sign Up", use_container_width=True, type="primary")
        
        if submit_btn:
            success, message = register_user(fullname, username, email, password, confirm_pwd)
            if success:
                st.success(message)
                st.toast("🎉 Account registered successfully!", icon="✅")
                # Wait briefly or direct user to log in
                st.session_state["auth_page"] = "login"
                st.rerun()
            else:
                st.error(f"⚠️ {message}")
                
    st.markdown("<div style='text-align: center; margin-top: 1rem;'>", unsafe_allow_html=True)
    st.markdown("<span style='color: #64748B;'>Already have an account?</span>", unsafe_allow_html=True)
    if st.button("Back to Login", key="go_to_login", use_container_width=True):
        st.session_state["auth_page"] = "login"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)
