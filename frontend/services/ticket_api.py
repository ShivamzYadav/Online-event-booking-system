"""
Ticket API service
"""
from typing import Dict, Any, List
from services.api_client import api_client
from config import ENDPOINTS


class TicketService:
    """Ticket management service"""
    
    @staticmethod
    def get_all_tickets(skip: int = 0, limit: int = 10) -> Dict[str, Any]:
        """Get all tickets for current user"""
        params = {
            "skip": skip,
            "limit": limit
        }
        return api_client.get(ENDPOINTS["tickets"]["list"], params=params)
    
    @staticmethod
    def validate_ticket(ticket_id: str) -> Dict[str, Any]:
        """Validate a ticket (entry validation)"""
        data = {
            "ticket_id": ticket_id
        }
        return api_client.post(ENDPOINTS["tickets"]["validate"], data)


# Service instance
ticket_service = TicketService()
