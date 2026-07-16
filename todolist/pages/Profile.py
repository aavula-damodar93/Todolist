import streamlit as st
from utils.database import read_json, TASKS_FILE
from auth.auth_utils import logout_user
from components.navbar import render_navbar
from components.footer import render_footer

def main() -> None:
    if not st.session_state.get("logged_in"):
        st.warning("Please sign in to access your Profile.")
        return

    user = st.session_state.user
    render_navbar("User Profile")
    
    # Calculate User Task Stats
    all_tasks = read_json(TASKS_FILE)
    user_tasks = [t for t in all_tasks if t.get("username") == user["username"]]
    
    total_tasks = len(user_tasks)
    completed_tasks = len([t for t in user_tasks if t.get("status") == "Completed"])
    pending_tasks = len([t for t in user_tasks if t.get("status") == "Pending"])
    
    # Extract Initials
    name_parts = user.get("name", "User").split()
    initials = "".join([part[0].upper() for part in name_parts[:2]]) if name_parts else "U"
    
    col_left, col_right = st.columns([1, 2])
    
    with col_left:
        # Beautiful circular SVG initials avatar placeholder
        st.markdown(
            f"""
            <div style="text-align: center; margin-top: 1rem;">
                <div style="width: 120px; height: 120px; border-radius: 50%; background: linear-gradient(135deg, var(--primary-light) 0%, var(--primary) 100%); color: white; display: flex; align-items: center; justify-content: center; font-size: 2.75rem; font-weight: 700; box-shadow: 0 10px 15px -3px rgba(79, 70, 229, 0.3); margin: 0 auto 1.5rem auto;">
                    {initials}
                </div>
                <h3 style="margin-bottom: 0.25rem; font-size: 1.25rem; font-weight: 700; color: var(--text-main);">{user.get('name')}</h3>
                <p style="color: var(--text-muted); font-size: 0.85rem; margin-bottom: 1.5rem;">@{user.get('username')}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Logout button
        if st.button("🚪 Log Out", key="profile_logout", type="primary", use_container_width=True):
            st.toast("👋 Logged out successfully!", icon="🔓")
            logout_user()
            
    with col_right:
        st.markdown("### 👤 Account Details")
        st.markdown(
            f"""
            <div class="taskflow-profile-details">
                <div style="margin-bottom: 12px;">
                    <span style="font-size: 0.75rem; color: var(--text-muted); font-weight: 600; text-transform: uppercase;">Full Name</span>
                    <div style="font-size: 1rem; font-weight: 500; color: var(--text-main);">{user.get('name')}</div>
                </div>
                <div style="margin-bottom: 12px;">
                    <span style="font-size: 0.75rem; color: var(--text-muted); font-weight: 600; text-transform: uppercase;">Username</span>
                    <div style="font-size: 1rem; font-weight: 500; color: var(--text-main);">@{user.get('username')}</div>
                </div>
                <div style="margin-bottom: 12px;">
                    <span style="font-size: 0.75rem; color: var(--text-muted); font-weight: 600; text-transform: uppercase;">Email Address</span>
                    <div style="font-size: 1rem; font-weight: 500; color: var(--text-main);">{user.get('email')}</div>
                </div>
                <div>
                    <span style="font-size: 0.75rem; color: var(--text-muted); font-weight: 600; text-transform: uppercase;">Joined Date</span>
                    <div style="font-size: 1rem; font-weight: 500; color: var(--text-main);">🗓️ {user.get('joined_date')}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        st.markdown("### 📊 Task Summary")
        col_s1, col_s2, col_s3 = st.columns(3)
        with col_s1:
            st.markdown(
                f"""
                <div class="taskflow-profile-stat-box stat-active">
                    <div style="font-size: 0.75rem; font-weight: 600; text-transform: uppercase;">ACTIVE TASKS</div>
                    <div style="font-size: 1.5rem; font-weight: 700; margin-top: 5px;">{total_tasks}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        with col_s2:
            st.markdown(
                f"""
                <div class="taskflow-profile-stat-box stat-completed">
                    <div style="font-size: 0.75rem; font-weight: 600; text-transform: uppercase;">COMPLETED</div>
                    <div style="font-size: 1.5rem; font-weight: 700; margin-top: 5px;">{completed_tasks}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        with col_s3:
            st.markdown(
                f"""
                <div class="taskflow-profile-stat-box stat-pending">
                    <div style="font-size: 0.75rem; font-weight: 600; text-transform: uppercase;">PENDING</div>
                    <div style="font-size: 1.5rem; font-weight: 700; margin-top: 5px;">{pending_tasks}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
    render_footer()

if __name__ == "__main__":
    main()
