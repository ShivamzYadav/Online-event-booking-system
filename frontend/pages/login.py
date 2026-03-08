"""
Login page
"""
import streamlit as st
from services.auth_api import auth_service
from utils.session_manager import SessionManager
from utils.helpers import validate_email, show_error_message, show_success_message


def login_page():
    """Render login page"""
    st.set_page_config(
        page_title="Login | Event Booking",
        page_icon="🔐",
        initial_sidebar_state="collapsed"
    )
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("# 🎫 Event Ticket Booking")
        st.markdown("### Login to Your Account")
        
        with st.form("login_form"):
            email = st.text_input(
                "Email",
                placeholder="your.email@example.com",
                key="login_email"
            )
            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password",
                key="login_password"
            )
            
            submit_button = st.form_submit_button("Login", use_container_width=True)
            
            if submit_button:
                if not email or not password:
                    show_error_message("Please fill in all fields")
                elif not validate_email(email):
                    show_error_message("Please enter a valid email")
                else:
                    with st.spinner("Logging in..."):
                        response = auth_service.login(email, password)
                        
                        if "error" not in response and "access_token" in response:
                            user_data = response.get("user", {})
                            role = user_data.get("role", "customer")
                            
                            SessionManager.set_user(
                                response["access_token"],
                                user_data,
                                role
                            )
                            
                            show_success_message("Login successful!")
                            st.rerun()
                        else:
                            error_msg = response.get("error") or response.get("detail", "Login failed")
                            show_error_message(error_msg)
        
        st.divider()
        
        col_reg1, col_reg2 = st.columns(2)
        with col_reg1:
            if st.button("Create Account", use_container_width=True):
                st.switch_page("pages/register.py")
        
        with col_reg2:
            if st.button("Back to Home", use_container_width=True):
                st.switch_page("pages/dashboard.py")


if __name__ == "__main__":
    SessionManager.initialize_session()
    
    # Redirect if already logged in
    if SessionManager.is_authenticated():
        st.switch_page("pages/dashboard.py")
    else:
        login_page()
