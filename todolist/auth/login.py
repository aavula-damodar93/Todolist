import streamlit as st
import os
from auth.auth_utils import login_user

def login_view() -> None:
    """
    Renders the glassmorphism Login page view.
    """
    # Load Logo
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    logo_path = os.path.join(base_dir, "assets", "logo.png")

    # Center alignment for branding
    st.markdown("<div style='text-align: center; margin-top: 2rem;'>", unsafe_allow_html=True)
    if os.path.exists(logo_path):
        st.image(logo_path, width=100)
    st.markdown(
        """
        <h1 style='font-size: 2.25rem; font-weight: 800; color: #2563EB; margin-bottom: 0.25rem;'>TaskFlow Pro</h1>
        <p style='color: #64748B; font-size: 1rem; margin-bottom: 1.5rem;'>Elevate Your Everyday Workflow</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Render Login Form inside streamlit form block (which gets CSS styled to glassmorphism)
    with st.form("login_form", clear_on_submit=False):
        st.markdown("<h3 style='text-align: center; margin-top: 0; color: #1E293B;'>Sign In to TaskFlow</h3>", unsafe_allow_html=True)
        
        username = st.text_input("Username", placeholder="Enter your username", key="login_username")
        password = st.text_input("Password", type="password", placeholder="Enter your password", key="login_password")
        
        col1, col2 = st.columns([1, 1])
        with col1:
            remember_me = st.checkbox("Remember Me", value=False, key="remember_me")
        with col2:
            forgot_pwd_expanded = st.form_submit_button("Forgot Password?", type="secondary")
            
        if forgot_pwd_expanded:
            st.info("💡 Password recovery hint: Resets are handled by System Admin. Contact admin@taskflowpro.com")
            
        submit_btn = st.form_submit_button("Sign In", use_container_width=True, type="primary")
        
        if submit_btn:
            if not username or not password:
                st.error("⚠️ Username and password are required.")
            else:
                success = login_user(username, password)
                if success:
                    st.toast("⚡ Welcome back, " + username + "!", icon="🔓")
                    st.success("Login successful! Redirecting...")
                    st.rerun()
                else:
                    st.error("❌ Invalid username or password.")
                    
    # Bottom redirect options
    st.markdown("<div style='text-align: center; margin-top: 1.5rem;'>", unsafe_allow_html=True)
    st.markdown("<span style='color: #64748B;'>New to TaskFlow Pro?</span>", unsafe_allow_html=True)
    if st.button("Create an Account", key="go_to_register", use_container_width=True):
        st.session_state["auth_page"] = "register"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)
