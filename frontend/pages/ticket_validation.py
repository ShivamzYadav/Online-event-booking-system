"""
Ticket validation and entry page
"""
import streamlit as st
from services.entry_api import entry_service
from utils.session_manager import SessionManager
from utils.helpers import show_success_message, show_error_message


def ticket_validation_page():
    """Render ticket validation page"""
    st.set_page_config(
        page_title="Validate Ticket | Event Booking",
        page_icon="✅",
        layout="wide"
    )
    
    st.markdown("# ✅ Validate Ticket Entry")
    
    # Check authentication
    if not SessionManager.is_authenticated():
        st.warning("Please login to validate tickets")
        if st.button("Go to Login"):
            st.switch_page("pages/login.py")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("## 🎫 Enter Ticket Information")
        
        with st.form("validation_form"):
            ticket_id = st.text_input(
                "Ticket ID",
                placeholder="Enter ticket ID or scan QR code"
            )
            
            submit = st.form_submit_button("Validate Entry", use_container_width=True)
            
            if submit:
                if not ticket_id:
                    show_error_message("Please enter a ticket ID")
                else:
                    with st.spinner("Validating ticket..."):
                        response = entry_service.validate_entry(ticket_id)
                        
                        if "error" not in response and response.get("valid"):
                            show_success_message("✅ Ticket is valid! Entry granted.")
                            st.json(response.get("data", {}))
                        else:
                            error_msg = response.get("error", response.get("message", "Validation failed"))
                            show_error_message(error_msg)
    
    with col2:
        st.markdown("## 📱 QR Code Scanner")
        st.info("QR code scanner functionality would be integrated here")


if __name__ == "__main__":
    SessionManager.initialize_session()
    ticket_validation_page()
