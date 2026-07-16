import streamlit as st
from datetime import date

def render_navbar(page_title: str) -> None:
    """
    Renders the SaaS top navigation bar with dynamic greetings and date display.
    """
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(f'<div class="saas-header">{page_title}</div>', unsafe_allow_html=True)
        today_str = date.today().strftime("%A, %B %d, %Y")
        st.markdown(f'<div class="saas-subheader">Manage your goals & track progress | {today_str}</div>', unsafe_allow_html=True)
    with col2:
        # Renders user session quick badge
        user_name = st.session_state.get("user", {}).get("name", "User")
        st.markdown(
            f"""
            <div style="text-align: right; padding-top: 5px;">
                <div style="font-weight: 600; font-size: 0.95rem; color: #1E293B;">👤 {user_name}</div>
                <div style="font-size: 0.75rem; color: #64748B;">SaaS Tier: Professional</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    st.markdown("---")
