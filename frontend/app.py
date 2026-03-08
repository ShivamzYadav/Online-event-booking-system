"""
Main Streamlit Application Entry Point
Event Ticket Booking System - Frontend
"""
import streamlit as st
from utils.session_manager import SessionManager
from config import PAGE_TITLE, PAGE_ICON, APP_NAME, APP_VERSION

# Page configuration must be first command
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session
SessionManager.initialize_session()

# Sidebar
with st.sidebar:
    st.markdown(f"# {PAGE_ICON} {APP_NAME}")
    st.markdown(f"Version {APP_VERSION}")
    st.divider()
    
    if SessionManager.is_authenticated():
        user = SessionManager.get_user()
        st.markdown(f"### 👤 {user.get('full_name', 'User')}")
        st.markdown(f"Role: `{SessionManager.get_role()}`")
        
        st.divider()
        st.markdown("### 🔗 Quick Links")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🏠 Home", use_container_width=True):
                st.switch_page("pages/dashboard.py")
        with col2:
            if st.button("🎬 Events", use_container_width=True):
                st.switch_page("pages/event_list.py")
        
        col3, col4 = st.columns(2)
        with col3:
            if st.button("💬 Support", use_container_width=True):
                st.switch_page("pages/support_page.py")
        with col4:
            if st.button("🚪 Logout", use_container_width=True):
                SessionManager.clear_session()
                st.success("Logged out successfully")
                st.rerun()
    else:
        st.markdown("### 🔐 Authentication")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Login", use_container_width=True):
                st.switch_page("pages/login.py")
        with col2:
            if st.button("Register", use_container_width=True):
                st.switch_page("pages/register.py")

# Main content
st.markdown(f"""
# 🎫 {APP_NAME}

Welcome to the **Event Ticket Booking System**! Your ultimate destination for discovering, booking, and managing event tickets.

""")

if SessionManager.is_authenticated():
    user = SessionManager.get_user()
    st.markdown(f"## Welcome back, {user.get('full_name', 'User')}! 👋")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.link_button("🎬 Browse Events", "pages/event_list.py")
    with col2:
        st.link_button("🎟️ My Tickets", "pages/ticket_confirmation.py")
    with col3:
        st.link_button("💬 Get Support", "pages/support_page.py")
else:
    st.markdown("""
    ## Get Started Today! 🚀
    
    ### Features:
    - ✨ Browse upcoming events
    - 🎫 Easy ticket booking
    - 💳 Secure payment processing
    - 🎟️ Digital tickets & QR codes
    - 💬 24/7 Customer support
    - 💸 Hassle-free refunds
    
    ### Quick Start:
    1. Create an account or login
    2. Browse available events
    3. Select and book tickets
    4. Receive digital tickets instantly
    5. Enjoy your event!
    """)
    
    col1, col2 = st.columns(2)
    with col1:
        st.link_button("🔐 Login", "pages/login.py", use_container_width=True)
    with col2:
        st.link_button("📝 Create Account", "pages/register.py", use_container_width=True)

st.divider()

# Footer
col_a, col_b, col_c = st.columns(3)
with col_a:
    st.caption("© 2024 Event Ticket Booking")
with col_b:
    st.caption("Support: support@eventbooking.com")
with col_c:
    st.caption("Privacy Policy | Terms of Service")
