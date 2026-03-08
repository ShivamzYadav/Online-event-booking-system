"""
Support API service
"""
from typing import Dict, Any
from services.api_client import api_client
from config import ENDPOINTS


class SupportService:
    """Support ticket management service"""
    
    @staticmethod
    def create_support_ticket(
        subject: str,
        message: str,
        category: str
    ) -> Dict[str, Any]:
        """Create a support ticket"""
        data = {
            "subject": subject,
            "message": message,
            "category": category
        }
        return api_client.post(ENDPOINTS["support"]["create"], data)
    
    @staticmethod
    def get_all_tickets(skip: int = 0, limit: int = 10) -> Dict[str, Any]:
        """Get all support tickets"""
        params = {
            "skip": skip,
            "limit": limit
        }
        return api_client.get(ENDPOINTS["support"]["list"], params=params)
    
    @staticmethod
    def update_ticket(ticket_id: str, status: str, response: str = None) -> Dict[str, Any]:
        """Update support ticket"""
        endpoint = ENDPOINTS["support"]["update"].format(ticket_id=ticket_id)
        data = {
            "status": status
        }
        if response:
            data["response"] = response
        
        return api_client.put(endpoint, data)


# Service instance
support_service = SupportService()
