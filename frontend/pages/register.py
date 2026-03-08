"""
Registration page
"""
import streamlit as st
from services.auth_api import auth_service
from utils.session_manager import SessionManager
from utils.helpers import validate_email, validate_password, show_error_message, show_success_message
from config import ROLES, ADMIN_ROLE, ORGANIZER_ROLE, CUSTOMER_ROLE


def register_page():
    """Render registration page"""
    st.set_page_config(
        page_title="Register | Event Booking",
        page_icon="📝",
        initial_sidebar_state="collapsed"
    )
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("# 🎫 Event Ticket Booking")
        st.markdown("### Create Your Account")
        
        with st.form("register_form"):
            full_name = st.text_input(
                "Full Name",
                placeholder="John Doe",
                key="reg_name"
            )
            email = st.text_input(
                "Email",
                placeholder="your.email@example.com",
                key="reg_email"
            )
            phone = st.text_input(
                "Phone Number",
                placeholder="+1 (555) 000-0000",
                key="reg_phone"
            )
            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter a strong password",
                key="reg_password"
            )
            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                placeholder="Re-enter your password",
                key="reg_confirm_password"
            )
            
            role = st.selectbox(
                "Account Type",
                options=[CUSTOMER_ROLE, ORGANIZER_ROLE],
                format_func=lambda x: x.capitalize(),
                key="reg_role"
            )
            
            agree_terms = st.checkbox("I agree to the Terms of Service")
            
            submit_button = st.form_submit_button("Create Account", use_container_width=True)
            
            if submit_button:
                # Validation
                if not all([full_name, email, phone, password, confirm_password]):
                    show_error_message("Please fill in all fields")
                elif not validate_email(email):
                    show_error_message("Please enter a valid email")
                elif password != confirm_password:
                    show_error_message("Passwords do not match")
                else:
                    is_valid, msg = validate_password(password)
                    if not is_valid:
                        show_error_message(msg)
                    elif not agree_terms:
                        show_error_message("Please agree to the Terms of Service")
                    else:
                        with st.spinner("Creating account..."):
                            response = auth_service.register(
                                email=email,
                                password=password,
                                full_name=full_name,
                                phone=phone,
                                role=role
                            )
                            
                            if "error" not in response and "access_token" in response:
                                user_data = response.get("user", {})
                                SessionManager.set_user(
                                    response["access_token"],
                                    user_data,
                                    role
                                )
                                
                                show_success_message("Account created successfully!")
                                st.rerun()
                            else:
                                error_msg = response.get("error") or response.get("detail", "Registration failed")
                                show_error_message(error_msg)
        
        st.divider()
        
        if st.button("Already have an account? Login", use_container_width=True):
            st.switch_page("pages/login.py")


if __name__ == "__main__":
    SessionManager.initialize_session()
    
    # Redirect if already logged in
    if SessionManager.is_authenticated():
        st.switch_page("pages/dashboard.py")
    else:
        register_page()
