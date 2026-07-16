import streamlit as st
import os

def render_sidebar_header() -> None:
    """
    Renders the custom branding, logo, and title at the top of the sidebar.
    """
    # Path to assets/logo.png
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    logo_path = os.path.join(base_dir, "assets", "logo.png")
    
    col1, col2 = st.sidebar.columns([1, 3])
    with col1:
        if os.path.exists(logo_path):
            st.image(logo_path, use_container_width=True)
        else:
            st.markdown("🚀")
    with col2:
        st.markdown(
            """
            <div style="line-height: 1.2;">
                <span style="font-size: 1.25rem; font-weight: 700; color: #2563EB;">TaskFlow</span>
                <span style="font-size: 1.25rem; font-weight: 700; color: #1E293B;">Pro</span>
                <div style="font-size: 0.7rem; color: #64748B; font-weight: 500;">Next-Gen Productivity</div>
            </div>
            """, 
            unsafe_allow_html=True
        )
    st.sidebar.markdown("<br>", unsafe_allow_html=True)
