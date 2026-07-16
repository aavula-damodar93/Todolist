import streamlit as st

def render_footer() -> None:
    """
    Renders the custom footer with copyright information at the bottom of each page.
    """
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown(
        """
        <div style="text-align: center; color: #94A3B8; font-size: 0.8rem; padding: 1.5rem 0; border-top: 1px solid #E2E8F0; margin-top: 2rem;">
            TaskFlow Pro &copy; 2026. All rights reserved. Designed for professional workflow efficiency.
        </div>
        """,
        unsafe_allow_html=True
    )
