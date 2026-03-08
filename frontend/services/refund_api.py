"""
Refund API service
"""
from typing import Dict, Any
from services.api_client import api_client
from config import ENDPOINTS


class RefundService:
    """Refund management service"""
    
    @staticmethod
    def create_refund(booking_id: str, reason: str) -> Dict[str, Any]:
        """Create a refund request"""
        data = {
            "booking_id": booking_id,
            "reason": reason
        }
        return api_client.post(ENDPOINTS["refunds"]["create"], data)
    
    @staticmethod
    def get_all_refunds(skip: int = 0, limit: int = 10) -> Dict[str, Any]:
        """Get all refund requests"""
        params = {
            "skip": skip,
            "limit": limit
        }
        return api_client.get(ENDPOINTS["refunds"]["list"], params=params)
    
    @staticmethod
    def get_refund_status(refund_id: str) -> Dict[str, Any]:
        """Get refund status"""
        endpoint = ENDPOINTS["refunds"]["status"].format(refund_id=refund_id)
        return api_client.get(endpoint)


# Service instance
refund_service = RefundService()
