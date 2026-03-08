# 🚀 Complete Deployment & Running Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environments support

## Project Structure

```
Hackathon/
├── backend/
│   ├── app/
│   ├── requirements.txt
│   └── venv/
├── frontend/
│   ├── pages/
│   ├── services/
│   ├── utils/
│   ├── requirements.txt
│   └── venv/
└── README.md (this file)
```

---

## 📦 Installation

### Step 1: Backend Installation

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
.\venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Frontend Installation

```bash
# Navigate to frontend
cd frontend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
.\venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## 🎯 Running the Application

### Method 1: Separate Terminals (Recommended)

**Terminal 1 - Backend:**
```bash
cd backend
# Activate virtual environment
# Windows: .\venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

# Start backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
# Activate virtual environment
# Windows: .\venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

# Start frontend
streamlit run app.py
```

### Method 2: Automated Setup Script (Windows)

```bash
# From project root
.\setup.ps1
```

This will:
- Check Python installation
- Create virtual environments
- Install all dependencies
- Provide startup instructions

---

## 🌐 Accessing the Application

Once both services are running:

| Service | URL | Purpose |
|---------|-----|---------|
| Frontend | http://localhost:8501 | User interface |
| Backend API | http://localhost:8000 | API endpoints |
| API Docs | http://localhost:8000/docs | Swagger documentation |
| Health Check | http://localhost:8000/health | Backend status |

---

## 📝 First Time Setup Checklist

- [ ] Clone/download project
- [ ] Navigate to project root
- [ ] Install backend dependencies
- [ ] Install frontend dependencies
- [ ] Start backend service
- [ ] Start frontend service
- [ ] Access http://localhost:8501
- [ ] Register test user
- [ ] Login and test functionality

---

## 🧪 Testing the Application

### 1. Health Check

```bash
# Check if backend is healthy
curl http://localhost:8000/health

# Expected response:
# {"status": "Server is running 🚀"}
```

### 2. User Registration
1. Open http://localhost:8501
2. Click "Create Account"
3. Fill in registration form
4. Submit

### 3. User Login
1. Click "Login"
2. Enter registered credentials
3. Submit

### 4. Browse Events
1. After login, click "Browse Events"
2. View list of events
3. Click event to see details

### 5. Complete Booking
1. From event detail page
2. Select number of tickets
3. Click "Proceed to Booking"
4. Complete checkout

---

## 🔧 Configuration

### Backend Configuration

Edit `backend/app/config.py`:
```python
DATABASE_URL = "mongodb://localhost:27017"
CORS_ORIGINS = ["http://localhost:8501"]
```

Edit `backend/.env`:
```
DATABASE_URL=mongodb://localhost:27017
SECRET_KEY=your_secret_key
```

### Frontend Configuration

Edit `frontend/config.py`:
```python
BACKEND_API_URL = "http://localhost:8000"
API_TIMEOUT = 30
```

Edit `frontend/.env`:
```
BACKEND_API_URL=http://localhost:8000
```

---

## 📊 Database

### MongoDB Setup (if using MongoDB)

1. **Install MongoDB**
   - Visit: https://www.mongodb.com/try/download/community
   - Follow installation guide for your OS

2. **Start MongoDB Service**
   ```bash
   # Windows - if installed as service
   net start MongoDB
   
   # Or run directly
   mongod
   ```

3. **Verify Connection**
   ```bash
   # Test connection
   mongosh
   ```

---

## 🐛 Troubleshooting

### Backend Won't Start

1. **Port Already in Use**
   ```bash
   # Use different port
   uvicorn app.main:app --port 8001
   ```
   Then update frontend `.env`:
   ```
   BACKEND_API_URL=http://localhost:8001
   ```

2. **Module Import Errors**
   ```bash
   # Reinstall dependencies
   pip install -r requirements.txt --force-reinstall
   ```

3. **Database Connection Error**
   - Ensure MongoDB is running
   - Check DATABASE_URL in config
   - Verify network connectivity

### Frontend Won't Start

1. **Port Already in Use**
   ```bash
   # Use different port
   streamlit run app.py --server.port=8502
   ```

2. **Module Not Found**
   ```bash
   # Reinstall dependencies
   pip install -r requirements.txt --force-reinstall
   ```

3. **Backend Connection Error**
   - Verify backend is running
   - Check BACKEND_API_URL in `.env`
   - Check firewall settings

### Can't Login

1. Verify user exists in database
2. Check backend logs for errors
3. Verify password is correct
4. Check auth service in backend

---

## 🔐 Security Notes

### Development
- Using default settings
- CORS allows localhost
- Debug mode enabled
- No authentication secrets required

### Production (Do Before Deploying)

1. **Change Secret Keys**
   ```python
   # backend/app/config.py
   SECRET_KEY = os.getenv("SECRET_KEY")  # Set strong secret
   ```

2. **Enable HTTPS**
   - Use SSL certificates
   - Update API URLs to HTTPS

3. **Restrict CORS**
   ```python
   CORS_ORIGINS = ["https://yourdomain.com"]
   ```

4. **Enable Database Authentication**
   ```
   DATABASE_URL=mongodb://user:password@host:27017/db
   ```

5. **Set Secure Environment Variables**
   - Use `.env` files (don't commit)
   - Use secrets management service
   - Use environment-specific settings

---

## 📈 Performance Tips

### Frontend
- Use browser cache
- Implement data pagination
- Minimize API calls
- Use session state caching

### Backend
- Implement database indexing
- Use connection pooling
- Cache frequently accessed data
- Implement rate limiting

### Monitoring
- Monitor API response times
- Track error rates
- Monitor database performance
- Track user activity

---

## 🚀 Upgrading

### Updating Dependencies

```bash
# Backend
cd backend
source venv/bin/activate  # or .\venv\Scripts\activate
pip install --upgrade -r requirements.txt

# Frontend
cd frontend
source venv/bin/activate  # or .\venv\Scripts\activate
pip install --upgrade -r requirements.txt
```

### Checking for Updates

```bash
pip list --outdated
```

---

## 📚 Additional Resources

- **Backend**: See `backend/README.md`
- **Frontend**: See `frontend/README.md`
- **Integration**: See `frontend/INTEGRATION.md`
- **Quick Start**: See `frontend/QUICKSTART.md`
- **API Docs**: http://localhost:8000/docs

---

## 🎯 Common Commands

### Terminal - Backend

```bash
# Navigate to backend
cd backend

# Activate virtual environment
.\venv\Scripts\activate          # Windows
source venv/bin/activate         # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload

# Run with specific host/port
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# View API documentation
# Visit: http://localhost:8000/docs
```

### Terminal - Frontend

```bash
# Navigate to frontend
cd frontend

# Activate virtual environment
.\venv\Scripts\activate          # Windows
source venv/bin/activate         # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py

# Run on specific port
streamlit run app.py --server.port 8501

# View logs
streamlit run app.py --logger.level=debug
```

---

## 🔄 Development Workflow

1. **Start Services**
   - Backend in Terminal 1
   - Frontend in Terminal 2

2. **Make Changes**
   - Both services have auto-reload
   - Changes reflect automatically

3. **Test Changes**
   - Use Streamlit UI
   - Or use API Docs UI

4. **Check Logs**
   - Backend: Check Terminal 1
   - Frontend: Check Terminal 2

5. **Debug Issues**
   - Check browser console (F12)
   - Check backend logs
   - Use Streamlit cache clear: Ctrl+R

---

## 💾 Backup & Recovery

### Database Backup

```bash
# Backup MongoDB
mongodump --out ./backup

# Restore MongoDB
mongorestore ./backup
```

### Configuration Backup

```bash
# Backup environment files
cp .env .env.backup
cp backend/app/config.py backend/app/config.py.backup
```

---

## 📞 Getting Help

1. **Check Documentation**
   - README.md files
   - Code comments
   - API documentation

2. **Check Logs**
   - Backend terminal output
   - Frontend terminal output
   - Browser console (F12)

3. **Common Issues**
   - See "Troubleshooting" section above
   - Check GitHub issues
   - Review integration guide

---

## ✨ Next Steps

1. ✅ Install dependencies
2. ✅ Start backend and frontend
3. ✅ Register test user
4. ✅ Test complete flow
5. ✅ Customize styling (optional)
6. ✅ Deploy to production (when ready)

---

## 🎉 You're Ready!

Everything is set up and ready to use. Start the services and begin exploring the Event Ticket Booking System!

**Happy Coding! 🚀**

---

## 📋 Quick Reference

| Task | Command |
|------|---------|
| Install Backend | `cd backend && pip install -r requirements.txt` |
| Install Frontend | `cd frontend && pip install -r requirements.txt` |
| Start Backend | `uvicorn app.main:app --reload` |
| Start Frontend | `streamlit run app.py` |
| View API Docs | `http://localhost:8000/docs` |
| Access Frontend | `http://localhost:8501` |
| Check Health | `curl http://localhost:8000/health` |

---

Last Updated: February 2024
Version: 1.0.0
