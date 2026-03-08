"""
Authentication API service
"""
from typing import Dict, Any
from services.api_client import api_client
from config import ENDPOINTS


class AuthService:
    """Authentication service for user login, register, and profile management"""
    
    @staticmethod
    def register(email: str, password: str, full_name: str, phone: str, role: str) -> Dict[str, Any]:
        """Register a new user"""
        data = {
            "email": email,
            "password": password,
            "name": full_name,
            "phone": phone,
            "role": role
        }
        return api_client.post(ENDPOINTS["auth"]["register"], data)
    
    @staticmethod
    def login(email: str, password: str) -> Dict[str, Any]:
        """Login user"""
        data = {
            "username": email,  # Some backends use username instead
            "password": password
        }
        return api_client.post(ENDPOINTS["auth"]["login"], data)
    
    @staticmethod
    def logout() -> Dict[str, Any]:
        """Logout user"""
        return api_client.post(ENDPOINTS["auth"]["logout"], {})
    
    @staticmethod
    def get_current_user() -> Dict[str, Any]:
        """Get current logged-in user details"""
        return api_client.get(ENDPOINTS["auth"]["me"])
    
    @staticmethod
    def refresh_token() -> Dict[str, Any]:
        """Refresh authentication token"""
        return api_client.post(ENDPOINTS["auth"]["refresh"], {})


# Service instance
auth_service = AuthService()
