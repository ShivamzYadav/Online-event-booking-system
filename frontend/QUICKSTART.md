# 🚀 Quick Start Guide

## Setup Instructions

### 1. Install Frontend Dependencies

From the `frontend` directory:

```bash
pip install -r requirements.txt
```

### 2. Configure Backend URL

Open `.env` file and verify:
```
BACKEND_API_URL=http://localhost:8000
```

### 3. Start the Frontend

```bash
streamlit run app.py
```

The frontend will be available at: **http://localhost:8501**

---

## Complete Setup (Backend + Frontend)

### Terminal 1: Backend
```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Terminal 2: Frontend
```bash
cd frontend
streamlit run app.py
```

---

## User Flows

### Customer User Flow
1. **Register** → Provide email, password, full name, phone
2. **Login** → Access dashboard
3. **Browse Events** → See all available events
4. **View Event Details** → Check event info, available seats
5. **Book Tickets** → Select quantity and proceed to checkout
6. **Checkout** → Complete payment (demo mode)
7. **View Tickets** → Download or view digital tickets
8. **Validate Ticket** → Scan QR code at venue entry
9. **Request Refund** → Submit refund with reason
10. **Support** → Create and track support tickets

### Organizer User Flow
1. **Register** → Select "Organizer" role
2. **Login** → Access dashboard
3. **Create Event** → Add event details, schedule, pricing
4. **Manage Events** → Edit or delete events
5. **View Bookings** → See who booked your events
6. **Analytics** → View event statistics

---

## API Endpoints Reference

### Authentication
```
POST   /auth/register          # Register new user
POST   /auth/login             # User login
POST   /auth/logout            # Logout
GET    /auth/me                # Get current user
POST   /auth/refresh           # Refresh token
```

### Events
```
GET    /events                 # List events (with pagination)
GET    /events/{event_id}      # Get event details
POST   /events                 # Create event (organizer only)
PUT    /events/{event_id}      # Update event
DELETE /events/{event_id}      # Delete event
```

### Bookings
```
GET    /bookings               # List user bookings
POST   /bookings               # Create booking
GET    /bookings/{booking_id}  # Get booking details
POST   /bookings/{booking_id}/cancel  # Cancel booking
```

### Tickets
```
GET    /tickets                # List user tickets
POST   /tickets/validate       # Validate ticket
```

### Refunds
```
POST   /refunds                # Create refund request
GET    /refunds                # List refunds
GET    /refunds/{refund_id}    # Get refund status
```

### Support
```
POST   /support                # Create support ticket
GET    /support                # List support tickets
PUT    /support/{ticket_id}    # Update support ticket
```

### Entry
```
POST   /entry/validate         # Validate ticket for entry
```

---

## File Structure Overview

```
frontend/
├── app.py                    # Main entry point
├── config.py                 # Configuration
├── .env                      # Environment variables
├── requirements.txt          # Dependencies
│
├── services/                 # API service layer
│   ├── api_client.py
│   ├── auth_api.py
│   ├── event_api.py
│   ├── booking_api.py
│   ├── ticket_api.py
│   ├── refund_api.py
│   ├── support_api.py
│   └── entry_api.py
│
├── pages/                    # Streamlit pages
│   ├── login.py
│   ├── register.py
│   ├── dashboard.py
│   ├── event_list.py
│   ├── event_detail.py
│   ├── cart_checkout.py
│   ├── ticket_confirmation.py
│   ├── ticket_validation.py
│   ├── refund_page.py
│   └── support_page.py
│
├── utils/                    # Utility functions
│   ├── session_manager.py    # User session handling
│   └── helpers.py            # Helper functions
│
└── .streamlit/
    └── config.toml           # Streamlit configuration
```

---

## Key Features

### Session Management
- User authentication state stored in Streamlit session
- Automatic token handling in API requests
- Session persistence across page navigations

### API Client
- Base API client with request/response handling
- Automatic Bearer token injection
- Error handling with user-friendly messages

### Page Navigation
- Multi-page Streamlit app
- Role-based page access
- Sidebar navigation with quick links

### Forms & Validation
- Email validation
- Password strength checking
- Form submission handling
- Success/error messaging

---

## Debugging Tips

### Check if Backend is Running
```bash
curl http://localhost:8000/docs
```

### View Streamlit Logs
```bash
streamlit run app.py --logger.level=debug
```

### Check Network Requests
- Use browser DevTools Network tab
- Check Streamlit terminal for API call logs

### Session Management
- Session state visible in Streamlit UI
- Check `st.session_state` in app for debugging

---

## Common Issues & Solutions

### "Connection Refused" Error
- ✅ Verify backend is running on port 8000
- ✅ Check `BACKEND_API_URL` in `.env`
- ✅ Verify firewall settings

### "Import Error"
- ✅ Run `pip install -r requirements.txt`
- ✅ Verify Python version (3.8+)
- ✅ Check virtual environment is activated

### "Page Not Found"
- ✅ Ensure page file is in `pages/` directory
- ✅ Use `st.switch_page()` for navigation
- ✅ Reload the app

### "Authentication Failed"
- ✅ Verify user exists in backend database
- ✅ Check backend auth service is working
- ✅ Review backend logs for errors

---

## Next Steps

1. ✅ Start both backend and frontend
2. ✅ Register a new test account
3. ✅ Create test events (as organizer)
4. ✅ Test booking flow (as customer)
5. ✅ Validate tickets at entry
6. ✅ Submit support tickets
7. ✅ Request refunds

---

## Performance Optimization

- **Caching**: Implement `@st.cache_data` for static data
- **Session**: Store user data in session to avoid repeated API calls
- **Pagination**: Use pagination for large datasets
- **Lazy Loading**: Load data only when needed

---

## Deployment

### Local Testing
```bash
streamlit run app.py
```

### Production Deployment
See [Streamlit Cloud Docs](https://docs.streamlit.io/streamlit-cloud/deploy-settings)

---

## Support

For issues or questions:
- 📧 Email: support@eventbooking.com
- 📚 Documentation: See README.md
- 🐛 Report bugs: Create GitHub issue

---

**Happy Booking! 🎫**
