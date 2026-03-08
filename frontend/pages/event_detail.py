"""
Event detail and booking page
"""
import streamlit as st
from services.event_api import event_service
from services.booking_api import booking_service
from utils.session_manager import SessionManager
from utils.helpers import format_date, format_currency, show_error_message, show_success_message


def event_detail_page():
    """Render event detail page"""
    st.set_page_config(
        page_title="Event Details | Event Booking",
        page_icon="🎬",
        layout="wide"
    )
    
    # Check authentication
    if not SessionManager.is_authenticated():
        st.warning("Please login to view event details")
        if st.button("Go to Login"):
            st.switch_page("pages/login.py")
        return
    
    # Get event ID from session or URL parameter
    if "selected_event_id" not in st.session_state:
        st.error("No event selected")
        if st.button("Back to Events"):
            st.switch_page("pages/event_list.py")
        return
    
    event_id = st.session_state.selected_event_id
    
    # Back button
    if st.button("← Back to Events"):
        st.switch_page("pages/event_list.py")
    
    st.divider()
    
    # Fetch event details
    with st.spinner("Loading event details..."):
        response = event_service.get_event(event_id)
        
        if "error" in response:
            show_error_message(response["error"])
            return
        
        event = response.get("data", response) if "data" in response else response
        
        # Display event details
        st.markdown(f"# {event['event_name']}")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Price per Ticket", format_currency(event['price']))
        with col2:
            st.metric("Total Seats", event.get('total_seats', 'N/A'))
        with col3:
            st.metric("Available Seats", event.get('available_seats', 'N/A'))
        with col4:
            st.metric("Date", format_date(event['event_date']))
        
        st.divider()
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("## 📝 Description")
            st.write(event.get('descriptions', 'No description'))
            
            st.markdown("## 📍 Venue")
            st.write(event.get('venue_name', 'TBA'))
        
        with col2:
            st.markdown("## 🎫 Book Tickets")
            
            available = int(event.get('available_seats', 0))
            
            if available > 0:
                quantity = st.number_input(
                    "Number of tickets",
                    min_value=1,
                    max_value=available,
                    value=1
                )
                
                total_price = quantity * event['price']
                st.metric("Total Price", format_currency(total_price))
                
                if st.button("Proceed to Booking", use_container_width=True):
                    st.session_state.booking_event_id = event_id
                    st.session_state.booking_quantity = quantity
                    st.switch_page("pages/cart_checkout.py")
            else:
                st.warning("This event is fully booked")


if __name__ == "__main__":
    SessionManager.initialize_session()
    event_detail_page()
