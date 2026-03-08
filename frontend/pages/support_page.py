"""
Support page for customer support
"""
import streamlit as st
from services.support_api import support_service
from utils.session_manager import SessionManager
from utils.helpers import format_date, create_status_badge, show_error_message, show_success_message


def support_page():
    """Render support page"""
    st.set_page_config(
        page_title="Support | Event Booking",
        page_icon="💬",
        layout="wide"
    )
    
    # Check authentication
    if not SessionManager.is_authenticated():
        st.warning("Please login to access support")
        if st.button("Go to Login"):
            st.switch_page("pages/login.py")
        return
    
    st.markdown("# 💬 Customer Support")
    
    tab1, tab2 = st.tabs(["Create Ticket", "My Tickets"])
    
    with tab1:
        st.markdown("## 📝 Create a Support Ticket")
        
        with st.form("support_form"):
            subject = st.text_input(
                "Subject",
                placeholder="Brief description of your issue"
            )
            
            category = st.selectbox(
                "Category",
                options=[
                    "Booking Issue",
                    "Payment Problem",
                    "Refund Request",
                    "Technical Support",
                    "Other"
                ]
            )
            
            message = st.text_area(
                "Message",
                placeholder="Describe your issue in detail...",
                height=200
            )
            
            submit = st.form_submit_button("Create Ticket", use_container_width=True)
            
            if submit:
                if not all([subject, message]):
                    show_error_message("Please fill in all fields")
                else:
                    with st.spinner("Creating support ticket..."):
                        response = support_service.create_support_ticket(
                            subject=subject,
                            message=message,
                            category=category
                        )
                        
                        if "error" not in response:
                            show_success_message("Support ticket created successfully!")
                            st.rerun()
                        else:
                            error_msg = response.get("error", "Failed to create ticket")
                            show_error_message(error_msg)
    
    with tab2:
        st.markdown("## 📋 Your Support Tickets")
        
        # Fetch user's support tickets
        with st.spinner("Loading tickets..."):
            response = support_service.get_all_tickets()
            
            if "error" in response:
                show_error_message(response["error"])
            else:
                tickets = response.get("data", [])
                
                if not tickets:
                    st.info("You don't have any support tickets")
                else:
                    for ticket in tickets:
                        with st.container(border=True):
                            col1, col2 = st.columns([3, 1])
                            
                            with col1:
                                st.markdown(f"### {ticket['subject']}")
                                st.write(f"**Category:** {ticket.get('category')}")
                                st.write(f"**Created:** {format_date(ticket.get('created_at', ''))}")
                            
                            with col2:
                                st.markdown("**Status**")
                                st.write(create_status_badge(ticket.get('status', 'open')))
                            
                            st.divider()
                            
                            st.markdown("**Your Message:**")
                            st.write(ticket.get('message'))
                            
                            if ticket.get('response'):
                                st.markdown("**Support Response:**")
                                st.success(ticket['response'])


if __name__ == "__main__":
    SessionManager.initialize_session()
    support_page()
