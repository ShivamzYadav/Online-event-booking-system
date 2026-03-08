# 🔗 Frontend-Backend Integration Guide

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    STREAMLIT FRONTEND                        │
│              (Runs on http://localhost:8501)                │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              app.py (Main Entry Point)              │   │
│  └──────────────────────┬──────────────────────────────┘   │
│                         │                                    │
│         ┌───────────────┼───────────────┐                   │
│         │               │               │                   │
│  ┌──────▼──────┐ ┌─────▼─────┐ ┌──────▼──────┐            │
│  │   Pages/    │ │ Services/ │ │  Utils/     │            │
│  │  (UI Layer) │ │(API Layer)│ │(Helpers)    │            │
│  └─────────────┘ └──────┬────┘ └─────────────┘            │
│                         │                                    │
│                         │ HTTP Requests                      │
│                         │ (Bearer Token)                     │
│                         └──────────────────┐                │
│                                           │                │
└───────────────────────────────────────────┼───────────────┘
                                           │
                            ┌──────────────▼─────────────┐
                            │    FASTAPI BACKEND         │
                            │ (Runs on :8000)            │
                            ├────────────────────────────┤
                            │ • Authentication           │
                            │ • Business Logic           │
                            │ • Database Operations      │
                            │ • API Endpoints            │
                            └────────────────────────────┘
```

## Communication Flow

### 1. User Login
```
USER INPUT (Streamlit UI)
        ↓
LoginPage (pages/login.py)
        ↓
AuthService.login() (services/auth_api.py)
        ↓
APIClient.post() (services/api_client.py)
        ↓
HTTP POST → /auth/login (Backend)
        ↓
Backend validates credentials
        ↓
Backend returns access_token
        ↓
APIClient receives response
        ↓
SessionManager.set_user() (utils/session_manager.py)
        ↓
Token stored in st.session_state
        ↓
User navigated to Dashboard
```

### 2. Browse Events
```
USER ACTION (View Events)
        ↓
EventListPage (pages/event_list.py)
        ↓
EventService.get_all_events() (services/event_api.py)
        ↓
APIClient.get() - includes Bearer token header
        ↓
HTTP GET → /events (Backend)
        ↓
Backend retrieves events from database
        ↓
Backend returns event list
        ↓
Streamlit displays events
```

### 3. Book Tickets
```
USER SELECT (Event + Quantity)
        ↓
EventDetailPage (pages/event_detail.py)
        ↓
CartCheckoutPage (pages/cart_checkout.py)
        ↓
BookingService.create_booking() (services/booking_api.py)
        ↓
APIClient.post() with booking details
        ↓
HTTP POST → /bookings (Backend)
        ↓
Backend creates booking record
        ↓
Backend returns booking_id + tickets
        ↓
TicketConfirmationPage displays tickets
```

## Authentication & Authorization

### Token Flow

1. **User Logs In**
   - Streamlit sends credentials to backend
   - Backend validates and returns JWT token

2. **Token Storage**
   - Token saved in `st.session_state`
   - Token automatically included in all API requests

3. **Token Usage**
   ```python
   # In APIClient.get_headers()
   headers = {
       "Authorization": f"Bearer {token}",
       "Content-Type": "application/json"
   }
   ```

4. **Token Validation**
   - Backend validates token in each request
   - Returns 401 if token expired/invalid
   - Frontend handles 401 and redirects to login

### Role-Based Access

Streamlit pages check user role:

```python
role = SessionManager.get_role()

if role == CUSTOMER_ROLE:
    # Show customer-specific pages
elif role == ORGANIZER_ROLE:
    # Show organizer-specific pages
elif role == ADMIN_ROLE:
    # Show admin-specific pages
```

## API Request/Response Cycle

### Request Structure

```python
# APIClient makes request with:
{
    "method": "POST",
    "url": "http://localhost:8000/auth/login",
    "headers": {
        "Content-Type": "application/json",
        "Authorization": "Bearer {token}"
    },
    "json": {
        "username": "user@example.com",
        "password": "password123"
    },
    "timeout": 30
}
```

### Response Handling

```python
# Success Response
{
    "access_token": "eyJhbGc...",
    "user": {
        "id": "123",
        "email": "user@example.com",
        "role": "customer"
    }
}

# Error Response
{
    "detail": "Invalid credentials",
    "status_code": 401
}
```

## Configuration

### Backend Configuration
```python
# In backend/app/config.py
BACKEND_API_URL = "http://localhost:8000"
CORS_ORIGINS = ["http://localhost:8501"]
```

### Frontend Configuration
```python
# In frontend/config.py
BACKEND_API_URL = "http://localhost:8000"
API_TIMEOUT = 30

# In frontend/.env
BACKEND_API_URL=http://localhost:8000
```

## Testing the Integration

### Test 1: Check Backend Health
```bash
curl http://localhost:8000/health
# Expected: {"status": "Server is running 🚀"}
```

### Test 2: Register User via Frontend
1. Open Streamlit app
2. Click "Register"
3. Fill in details
4. Submit
5. Check backend database for new user

### Test 3: Login & Browse Events
1. Login with created user
2. Navigate to Events
3. Verify events are loaded
4. Check browser network tab for API calls

### Test 4: Create Event (Organizer)
1. Register as organizer
2. Create new event
3. Verify in backend database
4. See it in customer event list

### Test 5: Complete Booking Flow
1. Login as customer
2. Browse events
3. Select event
4. Complete checkout
5. Verify booking in database

## Error Handling

### Frontend Error Handling
```python
try:
    response = api_client.get(endpoint)
    
    if "error" in response:
        st.error(f"❌ {response['error']}")
    else:
        # Process successful response
        
except Exception as e:
    st.error(f"❌ Unexpected error: {str(e)}")
```

### Common HTTP Status Codes

| Status | Meaning | Frontend Action |
|--------|---------|-----------------|
| 200 | Success | Process response |
| 400 | Bad Request | Show error to user |
| 401 | Unauthorized | Redirect to login |
| 403 | Forbidden | Show access denied |
| 404 | Not Found | Show not found |
| 500 | Server Error | Show error message |

## Debugging Integration Issues

### 1. Check Network Requests
```bash
# Terminal running Streamlit
# You'll see logs of API calls
```

### 2. Check Backend Logs
```bash
# Terminal running backend
# Look for request logs and errors
```

### 3. Use Python Debugging
```python
# In api_client.py
import logging
logging.basicConfig(level=logging.DEBUG)
```

### 4. Check CORS Issues
If you see CORS errors:
1. Verify backend CORS is enabled
2. Check CORS_ORIGINS includes `http://localhost:8501`
3. Restart backend after changes

## Performance Considerations

### 1. Caching
```python
@st.cache_data
def refresh_once(func):
    return func()
```

### 2. Session State
```python
# Avoid repeated API calls
if "user_data" not in st.session_state:
    st.session_state.user_data = api.get_user()
```

### 3. Pagination
```python
# Implement pagination for large datasets
response = event_service.get_all_events(skip=0, limit=10)
```

## Deployment Considerations

### Development
```bash
# Terminal 1: Backend
cd backend
uvicorn app.main:app --reload

# Terminal 2: Frontend
cd frontend
streamlit run app.py
```

### Staging/Production
- Use environment variables for API URL
- Implement proper error handling
- Add request logging
- Use HTTPS for API calls
- Implement request/response caching

## Security Checklist

- ✅ HTTPS enabled in production
- ✅ CORS properly configured
- ✅ Authentication tokens secure
- ✅ Password validation enforced
- ✅ SQL injection prevention (via ORM)
- ✅ Rate limiting on API endpoints
- ✅ Error messages don't leak sensitive info
- ✅ Environment variables for secrets

## Monitoring & Logging

### What to Log
- User authentication events
- API request/response times
- Database queries
- Error events
- User actions

### Debugging Tools
- Streamlit logger
- Backend framework logs
- Browser developer tools
- API testing tools (Postman, curl)

## Next Steps

1. ✅ Ensure both services running
2. ✅ Test user registration flow
3. ✅ Test authentication
4. ✅ Test event CRUD operations
5. ✅ Test booking workflow
6. ✅ Test error scenarios
7. ✅ Implement monitoring
8. ✅ Deploy to production

---

**Questions? Check the README.md or QUICKSTART.md files!**
