"""
Session management for user authentication state
"""
import streamlit as st
from config import SESSION_TOKEN_KEY, SESSION_USER_KEY, SESSION_ROLE_KEY


class SessionManager:
    """Manage user session state"""
    
    @staticmethod
    def initialize_session():
        """Initialize session state variables"""
        if SESSION_TOKEN_KEY not in st.session_state:
            st.session_state[SESSION_TOKEN_KEY] = None
        if SESSION_USER_KEY not in st.session_state:
            st.session_state[SESSION_USER_KEY] = None
        if SESSION_ROLE_KEY not in st.session_state:
            st.session_state[SESSION_ROLE_KEY] = None
    
    @staticmethod
    def set_user(token: str, user_data: dict, role: str):
        """Set user session data"""
        st.session_state[SESSION_TOKEN_KEY] = token
        st.session_state[SESSION_USER_KEY] = user_data
        st.session_state[SESSION_ROLE_KEY] = role
    
    @staticmethod
    def get_token() -> str:
        """Get current auth token"""
        return st.session_state.get(SESSION_TOKEN_KEY)
    
    @staticmethod
    def get_user() -> dict:
        """Get current user data"""
        return st.session_state.get(SESSION_USER_KEY)
    
    @staticmethod
    def get_role() -> str:
        """Get current user role"""
        return st.session_state.get(SESSION_ROLE_KEY)
    
    @staticmethod
    def is_authenticated() -> bool:
        """Check if user is authenticated"""
        return st.session_state.get(SESSION_TOKEN_KEY) is not None
    
    @staticmethod
    def clear_session():
        """Clear user session"""
        st.session_state[SESSION_TOKEN_KEY] = None
        st.session_state[SESSION_USER_KEY] = None
        st.session_state[SESSION_ROLE_KEY] = None


# Initialize session on module load
SessionManager.initialize_session()
