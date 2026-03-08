"""
Event API service
"""
from typing import Dict, Any, List, Optional
from services.api_client import api_client
from config import ENDPOINTS


class EventService:
    """Event management service"""
    
    @staticmethod
    def get_all_events(
        skip: int = 0,
        limit: int = 10,
        search: Optional[str] = None
    ) -> Dict[str, Any]:
        """Get all events with pagination and search"""
        params = {
            "skip": skip,
            "limit": limit
        }
        if search:
            params["search"] = search
        
        return api_client.get(ENDPOINTS["events"]["list"], params=params)
    
    @staticmethod
    def get_event(event_id: str) -> Dict[str, Any]:
        """Get event details"""
        endpoint = ENDPOINTS["events"]["detail"].format(event_id=event_id)
        return api_client.get(endpoint)
    
    @staticmethod
    def create_event(
        event_name: str,
        descriptions: str,
        event_date: str,
        venue_id: str,
        total_seats: int,
        price: float
    ) -> Dict[str, Any]:
        """Create a new event (organizer only)"""
        data = {
            "event_name": event_name,
            "descriptions": descriptions,
            "event_date": event_date,
            "venue_id": venue_id,
            "total_seats": total_seats,
            "price": price
        }
        return api_client.post(ENDPOINTS["events"]["create"], data)
    
    @staticmethod
    def update_event(event_id: str, **kwargs) -> Dict[str, Any]:
        """Update event details"""
        endpoint = ENDPOINTS["events"]["update"].format(event_id=event_id)
        return api_client.put(endpoint, kwargs)
    
    @staticmethod
    def delete_event(event_id: str) -> Dict[str, Any]:
        """Delete an event"""
        endpoint = ENDPOINTS["events"]["delete"].format(event_id=event_id)
        return api_client.delete(endpoint)


# Service instance
event_service = EventService()
