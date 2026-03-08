"""
Base API Client for communicating with backend
"""
import requests
import streamlit as st
from typing import Optional, Dict, Any
from config import BACKEND_API_URL, API_TIMEOUT, SESSION_TOKEN_KEY


class APIClient:
    """Base API client for all API calls"""
    
    def __init__(self, base_url: str = BACKEND_API_URL):
        self.base_url = base_url
        self.timeout = API_TIMEOUT
    
    def get_headers(self) -> Dict[str, str]:
        """Get request headers with auth token"""
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        
        # Add auth token if available
        if SESSION_TOKEN_KEY in st.session_state:
            token = st.session_state[SESSION_TOKEN_KEY]
            headers["Authorization"] = f"Bearer {token}"
        
        return headers
    
    def _make_request(
        self,
        method: str,
        endpoint: str,
        data: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Make HTTP request to backend"""
        try:
            url = f"{self.base_url}{endpoint}"
            
            response = requests.request(
                method=method,
                url=url,
                json=data,
                params=params,
                headers=self.get_headers(),
                timeout=self.timeout
            )
            
            response.raise_for_status()
            return response.json() if response.text else {}
            
        except requests.exceptions.ConnectionError:
            st.error("❌ Cannot connect to backend server")
            return {"error": "Connection failed"}
        except requests.exceptions.Timeout:
            st.error("⏱️ Request timeout")
            return {"error": "Timeout"}
        except requests.exceptions.HTTPError as e:
            error_msg = str(e)
            try:
                error_detail = response.json()
                if "detail" in error_detail:
                    error_msg = error_detail["detail"]
            except:
                pass
            st.error(f"❌ Error: {error_msg}")
            return {"error": error_msg}
        except Exception as e:
            st.error(f"❌ Unexpected error: {str(e)}")
            return {"error": str(e)}
    
    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make GET request"""
        return self._make_request("GET", endpoint, params=params)
    
    def post(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Make POST request"""
        return self._make_request("POST", endpoint, data=data)
    
    def put(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Make PUT request"""
        return self._make_request("PUT", endpoint, data=data)
    
    def patch(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Make PATCH request"""
        return self._make_request("PATCH", endpoint, data=data)
    
    def delete(self, endpoint: str, data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make DELETE request"""
        return self._make_request("DELETE", endpoint, data=data)


# Global API client instance
api_client = APIClient()
