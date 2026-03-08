"""
Helper functions for the frontend
"""
import streamlit as st
from datetime import datetime
from typing import Optional, List, Dict, Any


def format_currency(amount: float) -> str:
    """Format amount as currency"""
    return f"${amount:,.2f}"


def format_datetime(date_str: str, format: str = "%B %d, %Y %I:%M %p") -> str:
    """Format datetime string"""
    try:
        dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        return dt.strftime(format)
    except:
        return date_str


def format_date(date_str: str, format: str = "%B %d, %Y") -> str:
    """Format date string"""
    try:
        dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        return dt.strftime(format)
    except:
        return date_str


def show_success_message(message: str):
    """Show success message"""
    st.success(f"✅ {message}")


def show_error_message(message: str):
    """Show error message"""
    st.error(f"❌ {message}")


def show_info_message(message: str):
    """Show info message"""
    st.info(f"ℹ️ {message}")


def show_warning_message(message: str):
    """Show warning message"""
    st.warning(f"⚠️ {message}")


def create_metric_row(col1_label: str, col1_value: str, col2_label: str = None, col2_value: str = None):
    """Create a row of metrics"""
    cols = st.columns(2 if col2_label else 1)
    
    with cols[0]:
        st.metric(col1_label, col1_value)
    
    if col2_label and len(cols) > 1:
        with cols[1]:
            st.metric(col2_label, col2_value)


def create_status_badge(status: str) -> str:
    """Create a colored status badge"""
    status_colors = {
        "confirmed": "🟢",
        "pending": "🟡",
        "cancelled": "🔴",
        "completed": "🟢",
        "failed": "🔴",
        "open": "🟡",
        "closed": "🔴",
    }
    icon = status_colors.get(status.lower(), "⚪")
    return f"{icon} {status.upper()}"


def paginate_data(data: List[Dict[str, Any]], page: int, page_size: int = 10) -> tuple:
    """Paginate data and return data for page and total pages"""
    total = len(data)
    total_pages = (total + page_size - 1) // page_size
    start = (page - 1) * page_size
    end = start + page_size
    
    return data[start:end], total_pages


def create_dataframe_display(data: List[Dict[str, Any]], columns: List[str] = None) -> bool:
    """Display data as a table"""
    if not data:
        st.info("No data available")
        return False
    
    import pandas as pd
    df = pd.DataFrame(data)
    
    if columns:
        # Filter to requested columns
        available_cols = [col for col in columns if col in df.columns]
        df = df[available_cols]
    
    st.dataframe(df, use_container_width=True)
    return True


def validate_email(email: str) -> bool:
    """Validate email format"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_password(password: str, min_length: int = 8) -> tuple:
    """Validate password strength"""
    import re
    
    if len(password) < min_length:
        return False, f"Password must be at least {min_length} characters"
    
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain uppercase letters"
    
    if not re.search(r'[a-z]', password):
        return False, "Password must contain lowercase letters"
    
    if not re.search(r'[0-9]', password):
        return False, "Password must contain numbers"
    
    return True, "Password is strong"


def get_status_color(status: str) -> str:
    """Get color for status"""
    colors = {
        "confirmed": "green",
        "pending": "orange",
        "cancelled": "red",
        "completed": "green",
        "failed": "red",
        "open": "blue",
        "closed": "gray",
    }
    return colors.get(status.lower(), "gray")
