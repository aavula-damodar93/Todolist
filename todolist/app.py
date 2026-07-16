import streamlit as st
import os

# 1. Page Configuration (MUST be the first Streamlit command in the script)
st.set_page_config(
    page_title="TaskFlow Pro",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Inject CSS
def inject_custom_css() -> None:
    """
    Reads the style.css file and injects it into st.markdown for styling overrides.
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    css_path = os.path.join(base_dir, "assets", "style.css")
    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as f:
            css_content = f.read()
        st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)

inject_custom_css()

# 3. Session State Initialization
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "user" not in st.session_state:
    st.session_state["user"] = None
if "auth_page" not in st.session_state:
    st.session_state["auth_page"] = "login"

# 4. View Router
def main() -> None:
    if not st.session_state["logged_in"]:
        # If not logged in, hide sidebar and show custom login/register forms
        st.markdown(
            """
            <style>
                [data-testid="stSidebar"] {
                    display: none !important;
                }
            </style>
            """,
            unsafe_allow_html=True
        )
        
        if st.session_state["auth_page"] == "login":
            from auth.login import login_view
            login_view()
        else:
            from auth.register import register_view
            register_view()
    else:
        # Authenticated user dashboard navigation
        from components.sidebar import render_sidebar_header
        
        # Load sidebar branding header
        render_sidebar_header()
        
        # Define Pages
        dashboard = st.Page("pages/Dashboard.py", title="Dashboard", icon="📊", default=True)
        mytasks = st.Page("pages/MyTasks.py", title="My Tasks", icon="📋")
        history = st.Page("pages/History.py", title="History", icon="🗑️")
        profile = st.Page("pages/Profile.py", title="Profile", icon="👤")
        
        # Initialize and Run Navigation Router
        pg = st.navigation([dashboard, mytasks, history, profile])
        pg.run()

if __name__ == "__main__":
    main()
