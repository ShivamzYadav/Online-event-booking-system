"""
Main dashboard page
"""
import streamlit as st
from utils.session_manager import SessionManager
from utils.helpers import show_success_message, show_error_message
from config import ADMIN_ROLE, ORGANIZER_ROLE, CUSTOMER_ROLE


def dashboard_page():
    """Render dashboard page"""
    st.set_page_config(
        page_title="Dashboard | Event Booking",
        page_icon="🏠",
        layout="wide"
    )
    
    # Sidebar
    with st.sidebar:
        st.markdown("# 🎫 Event Booking System")
        st.divider()
        
        if SessionManager.is_authenticated():
            user = SessionManager.get_user()
            role = SessionManager.get_role()
            
            st.write(f"**Welcome!** 👋")
            st.write(f"**{user.get('full_name', 'User')}**")
            st.write(f"Role: `{role}`")
            
            st.divider()
            st.markdown("## Navigation")
            
            # Common for all roles
            if st.button("🎬 Browse Events", use_container_width=True):
                st.switch_page("pages/event_list.py")
            
            if role == CUSTOMER_ROLE:
                if st.button("🎫 My Bookings", use_container_width=True):
                    st.session_state.page = "bookings"
                
                if st.button("🎟️ My Tickets", use_container_width=True):
                    st.switch_page("pages/ticket_validation.py")
                
                if st.button("💸 Refunds", use_container_width=True):
                    st.switch_page("pages/refund_page.py")
            
            elif role == ORGANIZER_ROLE:
                if st.button("📊 My Events", use_container_width=True):
                    st.session_state.page = "events"
                
                if st.button("📝 Create Event", use_container_width=True):
                    st.session_state.page = "create_event"
            
            elif role == ADMIN_ROLE:
                if st.button("👥 Manage Users", use_container_width=True):
                    st.session_state.page = "users"
                
                if st.button("📊 Analytics", use_container_width=True):
                    st.session_state.page = "analytics"
            
            # Common
            if st.button("💬 Support", use_container_width=True):
                st.switch_page("pages/support_page.py")
            
            st.divider()
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("⚙️ Settings", use_container_width=True):
                    st.session_state.page = "settings"
            
            with col2:
                if st.button("🚪 Logout", use_container_width=True):
                    SessionManager.clear_session()
                    show_success_message("Logged out successfully!")
                    st.rerun()
        else:
            st.markdown("## Login to Continue")
            col1, col2 = st.columns(2)
            with col1:
                if st.button("Login", use_container_width=True):
                    st.switch_page("pages/login.py")
            with col2:
                if st.button("Register", use_container_width=True):
                    st.switch_page("pages/register.py")
    
    # Main content
    if not SessionManager.is_authenticated():
        st.markdown("""
        # 🎫 Welcome to Event Ticket Booking
        
        Your one-stop solution for discovering and booking event tickets!
        
        ## Features
        - 🔍 Browse upcoming events
        - 🎫 Easy ticket booking
        - 💳 Secure payments
        - 🎟️ Digital tickets
        - 💬 24/7 Support
        
        ### Get Started
        **Login or create an account to continue!**
        """)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔐 Login", use_container_width=True, key="main_login"):
                st.switch_page("pages/login.py")
        with col2:
            if st.button("📝 Register", use_container_width=True, key="main_register"):
                st.switch_page("pages/register.py")
    
    else:
        user = SessionManager.get_user()
        role = SessionManager.get_role()
        
        st.markdown(f"# 🎫 Welcome back, {user.get('full_name', 'User')}!")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Role", role.capitalize())
        with col2:
            st.metric("Email", user.get("email", "N/A"))
        with col3:
            st.metric("Phone", user.get("phone", "N/A"))
        
        st.divider()
        
        if role == CUSTOMER_ROLE:
            st.markdown("## 🎬 Quick Actions")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if st.button("Browse Events", key="qa_events"):
                    st.switch_page("pages/event_list.py")
            
            with col2:
                if st.button("My Bookings", key="qa_bookings"):
                    st.session_state.page = "bookings"
            
            with col3:
                if st.button("My Tickets", key="qa_tickets"):
                    st.switch_page("pages/ticket_validation.py")
        
        elif role == ORGANIZER_ROLE:
            st.markdown("## 🎬 Quick Actions")
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("Create Event", key="qa_create"):
                    st.session_state.page = "create_event"
            
            with col2:
                if st.button("View My Events", key="qa_my_events"):
                    st.session_state.page = "events"
        
        st.divider()
        st.markdown("## 📝 Recent Activity")
        st.info("Activity tracking coming soon...")


if __name__ == "__main__":
    SessionManager.initialize_session()
    dashboard_page()
