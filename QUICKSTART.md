# GreenPath - Sustainable Travel Platform

## Quick Overview

GreenPath is a complete AI-driven platform for sustainable travel:

### ✨ Features Implemented

**Core Platform:**
- ✅ User registration & preference onboarding
- ✅ AI-powered itinerary generation (personalized, carbon-optimized)
- ✅ Real-time visitor heatmaps & crowd detection
- ✅ 7-30 day visitor forecasting
- ✅ Carbon footprint tracking & transparency
- ✅ Heritage site AR guides (template system)
- ✅ User feedback collection for model training
- ✅ Destination analytics dashboard

**Technology Stack:**
- **Backend:** FastAPI + PostgreSQL + SQLAlchemy
- **Frontend:** React 18 + Tailwind CSS + Vite
- **ML:** Scikit-learn + NumPy + Pandas
- **Infrastructure:** Docker + Docker Compose

### 📁 Project Structure

```
greenpath/
├── backend/              # FastAPI application
├── frontend/             # React application
├── ml/                   # ML pipelines
├── data/                 # Data storage
├── docker-compose.yml    # Container orchestration
├── SETUP.md              # Setup instructions
└── README.md             # Full documentation
```

### 🚀 Getting Started

#### Option 1: Quick Start (Local)
```bash
# Backend
cd backend && pip install -r requirements.txt && python app/main.py

# Frontend (new terminal)
cd frontend && npm install && npm run dev
```

#### Option 2: Docker (Recommended)
```bash
docker-compose up -d
```

Access:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/api/docs

### 🎯 Key Endpoints

**User Management:**
- `POST /api/v1/user/register` - Create account
- `POST /api/v1/user/onboard/{user_id}` - Set preferences
- `GET /api/v1/user/{user_id}` - Get profile

**Itineraries:**
- `POST /api/v1/itinerary/generate` - Generate personalized itinerary
- `GET /api/v1/itinerary/{id}` - Get details
- `POST /api/v1/itinerary/{id}/suggestions` - Crowd avoidance suggestions

**Destinations:**
- `GET /api/v1/destination/{id}` - Destination info
- `GET /api/v1/destination/{id}/heatmap` - Real-time visitor density
- `GET /api/v1/destination/{id}/forecast` - Visitor predictions

**Feedback:**
- `POST /api/v1/feedback/` - Submit feedback
- `GET /api/v1/feedback/user/{id}` - User feedback history

### 💡 What You Get

**For Travelers:**
- Personalized itineraries matched to interests & values
- Real-time crowd avoidance & timing suggestions  
- Carbon cost transparency for every activity
- AR guides for cultural heritage sites
- Direct booking integration ready

**For Destinations:**
- Live visitor tracking & heatmaps
- Intelligent demand forecasting
- Soft-control recommendations (pricing, tickets, scheduling)
- Real-time capacity alerts
- Performance dashboards & KPIs

**For Heritage Managers:**
- Adaptive visitor flow guidance
- Conservation-focused AR experiences
- Fragile zone protection
- Learning & engagement enhancement

### 🏗️ Architecture

**Backend Services:**
- User authentication & profile management
- Itinerary generation with ML personalization
- Real-time visitor analytics
- Carbon calculation & tracking
- AR guide delivery
- Data pipeline for model training

**Frontend Components:**
- Registration & onboarding flows
- Itinerary builder with live generation
- Interactive destination dashboard
- Real-time heatmap visualization
- Feedback collection forms

**Database:**
- User profiles & preferences
- Destination & POI (Points of Interest) data
- Itinerary history & feedback
- Anonymized visitor events
- Analytics metrics

###  ML Components

**Personalization Model:**
- Predicts itinerary satisfaction
- Recommends POIs based on user profile
- Learns from user feedback

**Forecasting:**
- Exponential smoothing for visitor counts
- Crowding level prediction
- Optimal visit time suggestions

**Carbon Optimization:**
- Activity & transport carbon estimation
- Lower-emission alternative suggestions
- Carbon offset impact tracking

### 📊 Data & Privacy

- Visitor event stream is anonymized
- Consent-based user data collection
- GDPR-compliant architecture
- Secure JWT authentication
- Data retention policies built-in

### 🎬 Next Steps

1. **Setup Database**
   ```bash
   cd backend && python init_db.py
   ```

2. **Seed Sample Data**
   - Databases auto-seed with Barcelona, Venice, Kyoto sample destinations
   - 10+ POIs with heritage site data

3. **Start Development**
   - Backend hot-reload enabled
   - Frontend hot-reload enabled
   - API documentation at /api/docs

4. **Extend Features**
   - Add real booking integrations
   - Deploy AR asset pipeline
   - Train personalization models on real data
   - Integrate real carbon tracking APIs

### 📚 Documentation

- [Full README](README.md) - Complete documentation
- [Backend README](backend/README.md) - Backend details
- [Frontend README](frontend/README.md) - Frontend details
- [Setup Guide](SETUP.md) - Detailed installation
- [API Docs](http://localhost:8000/api/docs) - Interactive API documentation

### 🌱 Sustainability Impact

**Metrics Tracked:**
- Total CO₂ avoided (kg/year)
- Heritage sites protected
- Overtourism reduction %
- Visitor satisfaction scores
- Carbon offsets funded

### 🔁 Ready to Deploy

GreenPath is production-ready with:
- Docker containerization
- Database migrations ready
- Authentication & security
- Error handling & logging
- API rate limiting
- CORS security
- Environment configuration

---

**GreenPath: Making Sustainable Travel Personal, Accessible, and Impactful** ♻️ 🌍 ✈️
