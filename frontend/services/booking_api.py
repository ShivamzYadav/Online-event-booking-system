"""
Booking API service
"""
from typing import Dict, Any, List
from services.api_client import api_client
from config import ENDPOINTS


class BookingService:
    """Booking management service"""
    
    @staticmethod
    def get_all_bookings(skip: int = 0, limit: int = 10) -> Dict[str, Any]:
        """Get all bookings for current user"""
        params = {
            "skip": skip,
            "limit": limit
        }
        return api_client.get(ENDPOINTS["bookings"]["list"], params=params)
    
    @staticmethod
    def get_booking(booking_id: str) -> Dict[str, Any]:
        """Get booking details"""
        endpoint = ENDPOINTS["bookings"]["detail"].format(booking_id=booking_id)
        return api_client.get(endpoint)
    
    @staticmethod
    def create_booking(
        event_id: str,
        seat_ids: List[str],
        quantity: int
    ) -> Dict[str, Any]:
        """Create a new booking"""
        data = {
            "event_id": event_id,
            "seat_ids": seat_ids,
            "quantity": quantity
        }
        return api_client.post(ENDPOINTS["bookings"]["create"], data)
    
    @staticmethod
    def cancel_booking(booking_id: str) -> Dict[str, Any]:
        """Cancel a booking"""
        endpoint = ENDPOINTS["bookings"]["cancel"].format(booking_id=booking_id)
        return api_client.post(endpoint, {})


# Service instance
booking_service = BookingService()
