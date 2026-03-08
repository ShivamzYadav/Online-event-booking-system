# Streamlit Frontend for Event Ticket Booking System

A modern, responsive Streamlit-based frontend for the Event Ticket Booking System.

## Features

- 🔐 **Authentication**: Secure user login and registration
- 🎬 **Event Discovery**: Browse and search upcoming events
- 🎫 **Ticket Booking**: Easy and intuitive booking process
- 🎟️ **Ticket Management**: View and manage your tickets
- 💸 **Refund Requests**: Submit and track refund requests
- 💬 **Customer Support**: Create and manage support tickets
- ✅ **Entry Validation**: QR code based ticket validation
- 📊 **Dashboard**: Personalized user dashboard

## Installation

### Prerequisites
- Python 3.8 or higher
- Backend API running on `http://localhost:8000`

### Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment:**
   Create a `.env` file in the frontend directory:
   ```
   BACKEND_API_URL=http://localhost:8000
   STREAMLIT_SERVER_PORT=8501
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

The application will open at `http://localhost:8501`

## Project Structure

```
frontend/
├── app.py                 # Main Streamlit application
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables
│
├── services/
│   ├── api_client.py     # Base API client
│   ├── auth_api.py       # Authentication services
│   ├── event_api.py      # Event management services
│   ├── booking_api.py    # Booking services
│   ├── ticket_api.py     # Ticket services
│   ├── refund_api.py     # Refund services
│   ├── support_api.py    # Support ticket services
│   └── entry_api.py      # Entry validation services
│
├── pages/
│   ├── login.py          # Login page
│   ├── register.py       # Registration page
│   ├── dashboard.py      # Main dashboard
│   ├── event_list.py     # Event listing page
│   ├── event_detail.py   # Event details & booking
│   ├── cart_checkout.py  # Checkout page
│   ├── ticket_confirmation.py  # Ticket view
│   ├── ticket_validation.py    # Entry validation
│   ├── refund_page.py    # Refund management
│   └── support_page.py   # Customer support
│
└── utils/
    ├── session_manager.py # User session management
    └── helpers.py        # Utility functions
```

## API Integration

The frontend communicates with the backend FastAPI server using RESTful endpoints:

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - User login
- `POST /auth/logout` - User logout
- `GET /auth/me` - Get current user info

### Events
- `GET /events` - List all events
- `GET /events/{event_id}` - Get event details
- `POST /events` - Create event (organizer)
- `PUT /events/{event_id}` - Update event
- `DELETE /events/{event_id}` - Delete event

### Bookings
- `GET /bookings` - List user bookings
- `POST /bookings` - Create booking
- `GET /bookings/{booking_id}` - Get booking details
- `POST /bookings/{booking_id}/cancel` - Cancel booking

### Tickets
- `GET /tickets` - List user tickets
- `POST /tickets/validate` - Validate ticket

### Refunds
- `POST /refunds` - Create refund request
- `GET /refunds` - List refunds
- `GET /refunds/{refund_id}` - Get refund status

### Support
- `POST /support` - Create support ticket
- `GET /support` - List support tickets
- `PUT /support/{ticket_id}` - Update support ticket

### Entry
- `POST /entry/validate` - Validate ticket for entry

## User Roles

- **Customer**: Browse events, book tickets, manage bookings
- **Organizer**: Create and manage events
- **Admin**: System administration (optional)

## Configuration

Edit `config.py` to customize:

- Backend API URL
- API timeout
- Session state keys
- Endpoint definitions
- User roles

## Environment Variables

```
BACKEND_API_URL=http://localhost:8000
STREAMLIT_SERVER_PORT=8501
STREAMLIT_LOGGER_LEVEL=info
```

## Development

### Running in Development Mode
```bash
streamlit run app.py --logger.level=debug
```

### Adding New Pages

1. Create new file in `pages/` directory
2. Import required services and utilities
3. Check authentication with `SessionManager.is_authenticated()`
4. Use API services to fetch/send data
5. Add navigation link in [dashboard.py](pages/dashboard.py) sidebar

### Adding New Services

1. Create new file in `services/` directory
2. Import `api_client` from `api_client.py`
3. Create service class with static methods
4. Use `api_client.get()`, `.post()`, `.put()`, `.delete()` methods

## Security

- Authentication tokens stored in Streamlit session state
- Bearer token authentication for API requests
- Password validation with strength requirements
- Email validation for user registration
- Environment variables for sensitive data

## Troubleshooting

### Backend Connection Issues
- Ensure backend is running on `http://localhost:8000`
- Check `BACKEND_API_URL` in `.env` file
- Verify CORS settings in backend

### Login Issues
- Verify user credentials
- Check backend database for user records
- Review backend logs for authentication errors

### Page Navigation Issues
- Use `st.switch_page()` for multi-page navigation
- Ensure page files are in `pages/` directory
- Check session state management

## Performance Tips

1. Use pagination for large datasets
2. Cache API responses when appropriate
3. Minimize re-renders with session state
4. Use columns for layout instead of nested containers

## Future Enhancements

- [ ] QR code generation and scanning
- [ ] Payment gateway integration
- [ ] Email notifications
- [ ] Advanced analytics dashboard
- [ ] Event calendar view
- [ ] Seat map visualization
- [ ] Mobile app version
- [ ] Rating and reviews system

## Support

For issues and questions:
- Email: support@eventbooking.com
- Documentation: [Backend README](../backend/README.md)

## License

© 2024 Event Ticket Booking System. All rights reserved.
