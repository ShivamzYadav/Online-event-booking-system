"""
Refund request page
"""
import streamlit as st
from services.refund_api import refund_service
from services.booking_api import booking_service
from utils.session_manager import SessionManager
from utils.helpers import format_date, format_currency, create_status_badge, show_error_message, show_success_message


def refund_page():
    """Render refund page"""
    st.set_page_config(
        page_title="Refunds | Event Booking",
        page_icon="💸",
        layout="wide"
    )
    
    # Check authentication
    if not SessionManager.is_authenticated():
        st.warning("Please login to request refunds")
        if st.button("Go to Login"):
            st.switch_page("pages/login.py")
        return
    
    st.markdown("# 💸 Refunds & Returns")
    
    tab1, tab2 = st.tabs(["Request Refund", "Refund Status"])
    
    with tab1:
        st.markdown("## 📋 Request a Refund")
        
        # Fetch user's bookings
        with st.spinner("Loading your bookings..."):
            response = booking_service.get_all_bookings()
            
            if "error" in response:
                show_error_message(response["error"])
            else:
                bookings = response.get("data", [])
                
                if not bookings:
                    st.info("You don't have any bookings to refund")
                else:
                    with st.form("refund_form"):
                        # Booking selection
                        booking_options = {
                            f"{b['event_name']} - {format_date(b.get('created_at', ''))}": b['_id']
                            for b in bookings
                        }
                        
                        selected_booking = st.selectbox(
                            "Select Booking",
                            options=booking_options.keys()
                        )
                        
                        # Refund reason
                        reason = st.text_area(
                            "Reason for Refund",
                            placeholder="Tell us why you want a refund...",
                            height=100
                        )
                        
                        submit = st.form_submit_button("Request Refund", use_container_width=True)
                        
                        if submit:
                            if not reason:
                                show_error_message("Please provide a reason for refund")
                            else:
                                booking_id = booking_options[selected_booking]
                                
                                with st.spinner("Processing refund request..."):
                                    refund_response = refund_service.create_refund(
                                        booking_id=booking_id,
                                        reason=reason
                                    )
                                    
                                    if "error" not in refund_response:
                                        show_success_message("Refund request submitted successfully!")
                                        st.rerun()
                                    else:
                                        error_msg = refund_response.get("error", "Request failed")
                                        show_error_message(error_msg)
    
    with tab2:
        st.markdown("## 📊 Your Refunds")
        
        # Fetch user's refunds
        with st.spinner("Loading refunds..."):
            response = refund_service.get_all_refunds()
            
            if "error" in response:
                show_error_message(response["error"])
            else:
                refunds = response.get("data", [])
                
                if not refunds:
                    st.info("You have no refund requests")
                else:
                    for refund in refunds:
                        with st.container(border=True):
                            col1, col2, col3 = st.columns([2, 1, 1])
                            
                            with col1:
                                st.markdown(f"### Booking: {refund.get('booking_id')}")
                                st.write(f"Reason: {refund.get('reason')}")
                                st.write(f"Requested: {format_date(refund.get('created_at', ''))}")
                            
                            with col2:
                                st.markdown("**Status**")
                                st.write(create_status_badge(refund.get('status', 'pending')))
                            
                            with col3:
                                st.markdown("**Amount**")
                                st.write(format_currency(refund.get('amount', 0)))


if __name__ == "__main__":
    SessionManager.initialize_session()
    refund_page()
