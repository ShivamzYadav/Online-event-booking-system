"""
Ticket confirmation and management page
"""
import streamlit as st
from services.booking_api import booking_service
from services.ticket_api import ticket_service
from utils.session_manager import SessionManager
from utils.helpers import format_date, create_status_badge, show_error_message


def ticket_confirmation_page():
    """Render ticket confirmation page"""
    st.set_page_config(
        page_title="Tickets | Event Booking",
        page_icon="🎟️",
        layout="wide"
    )
    
    # Check authentication
    if not SessionManager.is_authenticated():
        st.warning("Please login to view tickets")
        if st.button("Go to Login"):
            st.switch_page("pages/login.py")
        return
    
    st.markdown("# 🎟️ My Tickets")
    
    # Fetch user's tickets
    with st.spinner("Loading your tickets..."):
        response = ticket_service.get_all_tickets()
        
        if "error" in response:
            show_error_message(response["error"])
            return
        
        tickets = response.get("data", [])
        
        if not tickets:
            st.info("You don't have any tickets yet")
            if st.button("Browse Events"):
                st.switch_page("pages/event_list.py")
            return
        
        # Display tickets
        for ticket in tickets:
            with st.container(border=True):
                col1, col2, col3 = st.columns([2, 1, 1])
                
                with col1:
                    st.markdown(f"### {ticket['event_name']}")
                    st.write(f"Ticket ID: `{ticket['_id']}`")
                    st.write(f"Event Date: {format_date(ticket['event_date'])}")
                
                with col2:
                    st.markdown("**Status**")
                    st.write(create_status_badge(ticket.get('status', 'valid')))
                
                with col3:
                    if st.button("View Details", key=f"ticket_{ticket['_id']}"):
                        st.session_state.selected_ticket_id = ticket['_id']
                        st.rerun()
                
                # Expanded details
                if "selected_ticket_id" in st.session_state and st.session_state.selected_ticket_id == ticket['_id']:
                    st.divider()
                    col_a, col_b, col_c = st.columns(3)
                    with col_a:
                        st.metric("Seat Number", ticket.get('seat_number', 'N/A'))
                    with col_b:
                        st.metric("Booking ID", ticket.get('booking_id', 'N/A'))
                    with col_c:
                        st.metric("Price", ticket.get('price', 'N/A'))
                    
                    # QR Code placeholder
                    st.markdown("**QR Code for Entry**")
                    st.info("QR code will be displayed here for venue entry")


if __name__ == "__main__":
    SessionManager.initialize_session()
    ticket_confirmation_page()
