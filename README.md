# 🎫 Event Ticket Booking System - Complete Project Guide

## 📋 Project Overview

A complete, production-ready event ticket booking system with:
- **Backend**: FastAPI REST API with authentication, events, bookings, and support
- **Frontend**: Streamlit web application for users and organizers

---

## 📂 Project Structure

```
Hackathon/
│
├── 📁 backend/                    # FastAPI Backend
│   ├── app/
│   │   ├── main.py               # Main app entry
│   │   ├── config.py             # Configuration
│   │   ├── db.py                 # Database setup
│   │   ├── models/               # Data models
│   │   ├── schemas/              # Pydantic schemas
│   │   ├── routers/              # API endpoints
│   │   ├── services/             # Business logic
│   │   ├── middleware/           # Middleware
│   │   └── core/                 # Core utilities
│   ├── requirements.txt          # Dependencies
│   └── README.md                 # Backend docs
│
├── 📁 frontend/                  # Streamlit Frontend
│   ├── app.py                    # Main app
│   ├── config.py                 # Configuration
│   ├── services/                 # API services
│   │   ├── api_client.py        # HTTP client
│   │   ├── auth_api.py
│   │   ├── event_api.py
│   │   ├── booking_api.py
│   │   ├── ticket_api.py
│   │   ├── refund_api.py
│   │   ├── support_api.py
│   │   └── entry_api.py
│   ├── pages/                    # UI pages
│   │   ├── login.py
│   │   ├── register.py
│   │   ├── dashboard.py
│   │   ├── event_list.py
│   │   ├── event_detail.py
│   │   ├── cart_checkout.py
│   │   ├── ticket_confirmation.py
│   │   ├── ticket_validation.py
│   │   ├── refund_page.py
│   │   └── support_page.py
│   ├── utils/                    # Utilities
│   │   ├── session_manager.py
│   │   └── helpers.py
│   ├── requirements.txt          # Dependencies
│   ├── .env                      # Environment config
│   ├── README.md                 # Frontend docs
│   ├── QUICKSTART.md             # Quick start guide
│   └── INTEGRATION.md            # Integration guide
│
├── 📄 DEPLOYMENT_GUIDE.md        # How to run everything
├── 📄 FRONTEND_SUMMARY.md        # Frontend features summary
├── 📄 setup.ps1                  # Automated setup script
└── 📄 README.md                  # This file

```

---

## 🎯 Quick Start

### For Beginners

1. **Read This First**
   - [QUICKSTART.md](frontend/QUICKSTART.md) - Get started in 5 minutes

2. **Then Read**
   - [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) - How to run services

3. **Finally Run**
   ```bash
   # Terminal 1: Backend
   cd backend
   uvicorn app.main:app --reload
   
   # Terminal 2: Frontend
   cd frontend
   streamlit run app.py
   ```

### For Advanced Users

1. **Read Architecture**
   - [INTEGRATION.md](frontend/INTEGRATION.md) - System architecture

2. **Read Documentation**
   - [Backend README](backend/README.md)
   - [Frontend README](frontend/README.md)

3. **Start Development**
   - Make your custom changes
   - Deploy to production

---

## 📚 Documentation Guide

### Frontend Documentation

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [README.md](frontend/README.md) | Complete feature documentation | 10 min |
| [QUICKSTART.md](frontend/QUICKSTART.md) | Quick setup & user flows | 5 min |
| [INTEGRATION.md](frontend/INTEGRATION.md) | Backend integration details | 10 min |

### Backend Documentation

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [Backend README](backend/README.md) | Complete API documentation | 10 min |

### Project Documentation

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) | How to run the project | 15 min |
| [FRONTEND_SUMMARY.md](FRONTEND_SUMMARY.md) | Frontend features overview | 5 min |
| This File | Project overview | 5 min |

---

## 🚀 Getting Started (5 Steps)

### Step 1: Install Dependencies

**Backend:**
```bash
cd backend
pip install -r requirements.txt
```

**Frontend:**
```bash
cd frontend
pip install -r requirements.txt
```

### Step 2: Start Backend

```bash
cd backend
uvicorn app.main:app --reload
```

Access API Docs: http://localhost:8000/docs

### Step 3: Start Frontend

```bash
cd frontend
streamlit run app.py
```

Access App: http://localhost:8501

### Step 4: Register & Login

1. Open http://localhost:8501
2. Click "Register"
3. Create test account
4. Login with credentials

### Step 5: Test Features

- Browse events
- Book tickets
- View tickets
- Request refunds
- Create support tickets

---

## 🎯 Features

### For Customers

✅ User registration & authentication
✅ Browse events with search
✅ View detailed event information
✅ Book tickets with quantity selection
✅ Secure checkout process
✅ Digital ticket generation
✅ QR code validation
✅ Request refunds
✅ Track refund status
✅ Create support tickets
✅ View ticket history

### For Organizers

✅ Create and manage events
✅ Set ticket pricing
✅ View bookings
✅ Track event statistics
✅ Manage venue information
✅ Update event details

### For Admins

✅ User management
✅ Event management (full control)
✅ Refund approval
✅ Support ticket management
✅ System analytics

---

## 🔐 Security Features

✅ JWT bearer token authentication
✅ Password strength validation  
✅ Email validation  
✅ Role-based access control  
✅ Protected API endpoints  
✅ CORS configuration  
✅ Secure session management  
✅ Input validation & sanitization  

---

## 📊 API Structure

### Main Endpoints

```
Authentication
├── POST   /auth/register
├── POST   /auth/login
├── POST   /auth/logout
├── GET    /auth/me
└── POST   /auth/refresh

Events
├── GET    /events (list)
├── GET    /events/{id} (detail)
├── POST   /events (create)
├── PUT    /events/{id} (update)
└── DELETE /events/{id}

Bookings
├── GET    /bookings
├── POST   /bookings
├── GET    /bookings/{id}
└── POST   /bookings/{id}/cancel

Tickets
├── GET    /tickets
└── POST   /tickets/validate

Refunds
├── POST   /refunds
├── GET    /refunds
└── GET    /refunds/{id}

Support
├── POST   /support
├── GET    /support
└── PUT    /support/{id}

Entry
└── POST   /entry/validate
```

---

## 🏗️ Architecture

### Layered Architecture

```
Presentation Layer (Streamlit UI)
          ↓
Service Layer (API Clients)
          ↓
HTTP Layer (Requests)
          ↓
API Server (FastAPI)
          ↓
Business Logic (Services)
          ↓
Data Access (Database)
```

### Data Flow

```
User Input → Streamlit UI
    ↓
Service Methods
    ↓
API Client (with Auth)
    ↓
HTTP Request to Backend
    ↓
Backend Validation & Processing
    ↓
Database Operations
    ↓
Response Back
    ↓
Streamlit Display
```

---

## 💻 Technology Stack

### Backend
- **Framework**: FastAPI
- **Database**: MongoDB
- **Authentication**: JWT
- **Validation**: Pydantic
- **Server**: Uvicorn

### Frontend
- **Framework**: Streamlit
- **HTTP Client**: Requests
- **Session Management**: Streamlit Session State
- **Styling**: Streamlit Built-in

### Common
- **Language**: Python 3.8+
- **Package Manager**: pip
- **Virtual Env**: venv

---

## 🔧 Configuration

### Environment Variables

**Frontend** (`.env`):
```
BACKEND_API_URL=http://localhost:8000
```

**Backend** (`.env` if using):
```
DATABASE_URL=mongodb://localhost:27017
SECRET_KEY=your_secret_key
```

---

## 📈 System Requirements

- Python 3.8 or higher
- 100MB disk space (minimum)
- 256MB RAM (minimum)
- Internet connection (for dependencies)

Optional:
- MongoDB 4.4+ (if running locally)

---

## 🎓 Learning Path

### Beginner
1. Read QUICKSTART.md
2. Run the application
3. Test user workflows
4. Explore UI

### Intermediate
1. Read INTEGRATION.md
2. Understand API communication
3. Explore backend code
4. Understand session management

### Advanced
1. Read all documentation
2. Modify existing features
3. Add new features
4. Deploy to production

---

## 🔍 Code Organization

### Frontend Services

Each service handles a specific domain:
- `auth_api.py` - User authentication
- `event_api.py` - Event management
- `booking_api.py` - Booking operations
- `ticket_api.py` - Ticket management
- `refund_api.py` - Refund requests
- `support_api.py` - Support tickets
- `entry_api.py` - Entry validation

### Frontend Pages

Each page handles a user workflow:
- `login.py` - Authentication
- `register.py` - Account creation
- `dashboard.py` - Main hub
- `event_list.py` - Event discovery
- `event_detail.py` - Event booking
- `cart_checkout.py` - Payment
- `ticket_confirmation.py` - Ticket view
- `ticket_validation.py` - Entry validation
- `refund_page.py` - Refund management
- `support_page.py` - Support tickets

---

## 🐛 Debugging

### Check Backend Health
```bash
curl http://localhost:8000/health
```

### View API Documentation
```
http://localhost:8000/docs
```

### Check Frontend Logs
```bash
streamlit run app.py --logger.level=debug
```

### Browser DevTools
Press F12 to see network requests and console errors

---

## 📦 Dependencies

### Backend
- fastapi
- uvicorn
- pydantic
- pymongo
- python-jose
- passlib
- python-multipart

### Frontend
- streamlit
- requests
- python-dotenv
- pandas
- pydantic

---

## 🚀 Deployment

### Local Development
```bash
# Backend
cd backend
uvicorn app.main:app --reload

# Frontend
cd frontend
streamlit run app.py
```

### Production (Recommended)
- Use Docker containers
- Deploy to cloud (AWS, Azure, GCP)
- Use environment-specific configs
- Enable HTTPS
- Set up monitoring & logging

See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) for details.

---

## 📞 Support

- **Questions?** Check the documentation first
- **Bug Found?** Check the troubleshooting section
- **Feature Idea?** Open an issue

### Documentation
- Frontend: [frontend/README.md](frontend/README.md)
- Backend: [backend/README.md](backend/README.md)
- Integration: [frontend/INTEGRATION.md](frontend/INTEGRATION.md)
- Quick Start: [frontend/QUICKSTART.md](frontend/QUICKSTART.md)

---

## 🎉 What's Included

### ✅ Complete Frontend
- 10+ pages
- 7 API service modules
- Session management
- Form validation
- Error handling
- Documentation

### ✅ Complete Backend
- 6 routers (auth, admin, organizer, customer, support, entry)
- 10 data models
- Authentication system
- Database operations
- API documentation

### ✅ Full Documentation
- Setup guides
- Integration documentation
- API reference
- Troubleshooting guides
- Code comments

---

## 🎯 Next Steps

1. **Run the Application**
   - Start backend
   - Start frontend
   - Test workflows

2. **Customize**
   - Update branding
   - Adjust styling
   - Modify features

3. **Deploy**
   - Set up hosting
   - Configure domains
   - Enable HTTPS

4. **Maintain**
   - Monitor performance
   - Handle support requests
   - Update features as needed

---

## 📝 Notes

- Both services must run for full functionality
- Frontend connects to backend via API
- All data stored in backend database
- Sessions managed by Streamlit
- Authentication via JWT tokens

---

## 📅 Version

- **Version**: 1.0.0
- **Last Updated**: February 2024
- **Status**: Production Ready

---

## 🙏 Thank You!

Thank you for using the Event Ticket Booking System! We hope you enjoy building with it.

**Happy Coding! 🚀**

---

## 📋 Quick Reference Table

| Item | Location | Purpose |
|------|----------|---------|
| Main Frontend App | `frontend/app.py` | Entry point for UI |
| Main Backend App | `backend/app/main.py` | Entry point for API |
| API Documentation | http://localhost:8000/docs | Interactive API docs |
| Frontend App | http://localhost:8501 | User interface |
| Configuration | `config.py` files | App settings |
| Environment | `.env` files | Sensitive config |
| Documentation | `README.md` files | Feature docs |

---

**Start here → [QUICKSTART.md](frontend/QUICKSTART.md)**
