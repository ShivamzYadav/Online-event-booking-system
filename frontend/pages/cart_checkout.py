"""
Cart and checkout page
"""
import streamlit as st
from services.booking_api import booking_service
from services.event_api import event_service
from utils.session_manager import SessionManager
from utils.helpers import format_currency, show_error_message, show_success_message


def cart_checkout_page():
    """Render cart and checkout page"""
    st.set_page_config(
        page_title="Checkout | Event Booking",
        page_icon="🛒",
        layout="wide"
    )
    
    # Check authentication
    if not SessionManager.is_authenticated():
        st.warning("Please login to checkout")
        if st.button("Go to Login"):
            st.switch_page("pages/login.py")
        return
    
    # Check if booking details exist
    if "booking_event_id" not in st.session_state:
        st.error("No items in cart")
        if st.button("Back to Events"):
            st.switch_page("pages/event_list.py")
        return
    
    st.markdown("# 🛒 Checkout")
    
    event_id = st.session_state.booking_event_id
    quantity = st.session_state.booking_quantity
    
    # Fetch event details
    with st.spinner("Loading order details..."):
        response = event_service.get_event(event_id)
        
        if "error" in response:
            show_error_message(response["error"])
            return
        
        event = response.get("data", response) if "data" in response else response
        
        # Display order summary
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("## 📋 Order Summary")
            
            with st.container(border=True):
                st.write(f"**Event:** {event['event_name']}")
                st.write(f"**Quantity:** {quantity} ticket(s)")
                st.write(f"**Price per ticket:** {format_currency(event['price'])}")
                
                st.divider()
                
                subtotal = quantity * event['price']
                tax = subtotal * 0.1  # 10% tax
                total = subtotal + tax
                
                col_a, col_b = st.columns(2)
                with col_a:
                    st.metric("Subtotal", format_currency(subtotal))
                with col_b:
                    st.metric("Tax (10%)", format_currency(tax))
                
                st.markdown(f"### Total: {format_currency(total)}")
        
        with col2:
            st.markdown("## 💳 Payment")
            
            with st.form("payment_form"):
                st.text_input("Card Holder Name", placeholder="John Doe")
                st.text_input("Card Number", placeholder="4111 1111 1111 1111", type="password")
                
                col_mm, col_yy, col_cvv = st.columns(3)
                with col_mm:
                    st.text_input("MM", placeholder="12", max_chars=2)
                with col_yy:
                    st.text_input("YY", placeholder="25", max_chars=2)
                with col_cvv:
                    st.text_input("CVV", placeholder="123", type="password", max_chars=3)
                
                if st.form_submit_button("Complete Booking", use_container_width=True):
                    with st.spinner("Processing payment..."):
                        # Create booking
                        booking_response = booking_service.create_booking(
                            event_id=event_id,
                            seat_ids=[],  # Auto-assign seats
                            quantity=quantity
                        )
                        
                        if "error" not in booking_response and "booking_id" in booking_response:
                            st.session_state.booking_id = booking_response["booking_id"]
                            show_success_message("Booking completed successfully!")
                            st.rerun()
                        else:
                            error_msg = booking_response.get("error", "Booking failed")
                            show_error_message(error_msg)


if __name__ == "__main__":
    SessionManager.initialize_session()
    cart_checkout_page()
