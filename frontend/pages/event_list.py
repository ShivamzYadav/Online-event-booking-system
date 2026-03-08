"""
Event list page
"""
import streamlit as st
from services.event_api import event_service
from utils.session_manager import SessionManager
from utils.helpers import format_date, format_currency, show_error_message


def event_list_page():
    """Render event list page"""
    st.set_page_config(
        page_title="Events | Event Booking",
        page_icon="🎬",
        layout="wide"
    )
    
    st.markdown("# 🎬 Browse Events")
    
    # Check authentication
    if not SessionManager.is_authenticated():
        st.warning("Please login to view events")
        if st.button("Go to Login"):
            st.switch_page("pages/login.py")
        return
    
    # Search and filter
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        search_query = st.text_input("🔍 Search events", placeholder="Event name...")
    
    with col2:
        skip = st.number_input("Skip", min_value=0, step=10)
    
    with col3:
        if st.button("🔄 Refresh"):
            st.rerun()
    
    st.divider()
    
    # Fetch events
    with st.spinner("Loading events..."):
        response = event_service.get_all_events(skip=skip, search=search_query)
        
        if "error" in response:
            show_error_message(response["error"])
            return
        
        events = response.get("data", [])
        
        if not events:
            st.info("No events found")
            return
        
        # Display events
        for event in events:
            col1, col2 = st.columns([3, 1])
            
            with col1:
                with st.container(border=True):
                    st.markdown(f"### {event['event_name']}")
                    st.markdown(f"📍 Venue: `{event.get('venue_name', 'TBA')}`")
                    st.markdown(f"📅 Date: {format_date(event['event_date'])}")
                    st.markdown(f"💰 Price: {format_currency(event['price'])}")
                    st.markdown(f"🎫 Available Seats: {event.get('available_seats', 'N/A')}")
                    st.markdown(f"📝 {event.get('descriptions', 'No description')[:100]}...")
            
            with col2:
                if st.button("View Details", key=f"view_{event['_id']}", use_container_width=True):
                    st.session_state.selected_event_id = event['_id']
                    st.switch_page("pages/event_detail.py")


if __name__ == "__main__":
    SessionManager.initialize_session()
    event_list_page()
