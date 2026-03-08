"""
Entry/QR Code Validation API service
"""
from typing import Dict, Any
from services.api_client import api_client
from config import ENDPOINTS


class EntryService:
    """Entry validation service for QR code scanning"""
    
    @staticmethod
    def validate_entry(ticket_id: str, entry_data: str = None) -> Dict[str, Any]:
        """Validate entry with ticket ID or QR code data"""
        data = {
            "ticket_id": ticket_id
        }
        if entry_data:
            data["entry_data"] = entry_data
        
        return api_client.post(ENDPOINTS["entry"]["validate"], data)


# Service instance
entry_service = EntryService()
