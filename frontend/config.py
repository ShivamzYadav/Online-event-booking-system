"""
Configuration for Streamlit Frontend
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Backend API Configuration
BACKEND_API_URL = os.getenv("BACKEND_API_URL", "http://localhost:8000")
API_TIMEOUT = 30

# Streamlit Configuration
STREAMLIT_THEME = "dark"
PAGE_TITLE = "Event Ticket Booking System"
PAGE_ICON = "🎫"

# Session State Keys
SESSION_TOKEN_KEY = "auth_token"
SESSION_USER_KEY = "user_data"
SESSION_ROLE_KEY = "user_role"

# Application Configuration
APP_NAME = "Event Ticket Booking"
APP_VERSION = "1.0.0"

# API Endpoints
ENDPOINTS = {
    "auth": {
        "login": "/auth/login",
        "register": "/auth/register",
        "logout": "/auth/logout",
        "refresh": "/auth/refresh",
        "me": "/auth/me"
    },
    "events": {
        "list": "/events",
        "detail": "/events/{event_id}",
        "create": "/events",
        "update": "/events/{event_id}",
        "delete": "/events/{event_id}"
    },
    "bookings": {
        "list": "/bookings",
        "create": "/bookings",
        "detail": "/bookings/{booking_id}",
        "cancel": "/bookings/{booking_id}/cancel"
    },
    "tickets": {
        "list": "/tickets",
        "validate": "/tickets/validate"
    },
    "refunds": {
        "create": "/refunds",
        "list": "/refunds",
        "status": "/refunds/{refund_id}"
    },
    "support": {
        "create": "/support",
        "list": "/support",
        "update": "/support/{ticket_id}"
    },
    "entry": {
        "validate": "/entry/validate"
    }
}

# User Roles
ADMIN_ROLE = "admin"
ORGANIZER_ROLE = "organizer"
CUSTOMER_ROLE = "customer"

ROLES = [ADMIN_ROLE, ORGANIZER_ROLE, CUSTOMER_ROLE]
