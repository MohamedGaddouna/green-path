# GreenPath - Sustainable Tourism Platform for Tunisia

## 📊 **[View Presentation](https://gamma.app/docs/GreenPath-2mfvelyhvpjic0x)**

## Overview
GreenPath is an AI-driven platform that personalizes travel experiences while minimizing environmental and social impact.

## Project Structure

```
greenpath/
├── backend/               # FastAPI backend
│   ├── app/
│   │   ├── api/          # API endpoints
│   │   ├── models/       # Database models
│   │   ├── schemas/      # Pydantic schemas
│   │   ├── services/     # Business logic
│   │   ├── core/         # Configuration & database
│   │   ├── ml/           # ML models
│   │   └── main.py       # FastAPI app
│   ├── requirements.txt
│   └── README.md
│
├── frontend/              # React frontend
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── services/     # API client & store
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── README.md
│
├── ml/                    # ML pipeline (data processing)
├── data/                  # Data files
└── docs/                  # Documentation
```

## Key Features

### For Travelers
- Personalized itinerary generation (multi-day)
- Real-time crowd avoidance suggestions
- Carbon footprint transparency & scoring
- AR guides for heritage sites
- Booking integration

### For Destinations
- Real-time visitor heatmaps
- 7-30 day forecasts
- Capacity management alerts
- Soft-control recommendations
- KPI dashboards

### For Heritage Managers
- Adaptive visitor flows
- Conservation-focused content
- Fragile zone protection
- Learning enhancement

## API Endpoints

### User Management
- `POST /api/v1/user/register` - User registration
- `POST /api/v1/user/onboard/{user_id}` - Onboard with preferences
- `GET /api/v1/user/{user_id}` - Get user profile

### Itineraries
- `POST /api/v1/itinerary/generate` - Generate personalized itinerary
- `GET /api/v1/itinerary/{itinerary_id}` - Get itinerary details
- `POST /api/v1/itinerary/{itinerary_id}/suggestions` - Get crowd avoidance suggestions
- `POST /api/v1/itinerary/{itinerary_id}/save` - Save itinerary

### Destinations
- `GET /api/v1/destination/{destination_id}` - Get destination info
- `GET /api/v1/destination/{destination_id}/heatmap` - Real-time visitor heatmap
- `GET /api/v1/destination/{destination_id}/forecast` - Visitor forecast

### Feedback & Analytics
- `POST /api/v1/feedback/` - Submit user feedback
- `GET /api/v1/feedback/user/{user_id}` - Get user feedback
- `GET /api/v1/feedback/itinerary/{itinerary_id}` - Get itinerary feedback

## Core Technologies

**Backend:**
- FastAPI (modern Python framework)
- PostgreSQL (database)
- SQLAlchemy (ORM)
- NumPy/Scikit-learn (ML)
- Pydantic (data validation)

**Frontend:**
- React 18
- React Router (navigation)
- Axios (HTTP client)
- Zustand (state management)
- Tailwind CSS (styling)
- Vite (build tool)

## Running the Application

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python app/main.py
```
API: http://localhost:8000

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
Frontend: http://localhost:3000

## Database Setup

```bash
# Create PostgreSQL database
createdb greenpath

# Set environment variables
export DATABASE_URL="postgresql://user:password@localhost:5432/greenpath"

# Backend will auto-create tables on first run
```

## Data Architecture

### User Data
- Preferences (interests, pace, budget, sustainability priority)
- Carbon tracking & offsets
- Feedback history

###Destination Data
- Real-time visitor counts
- Hourly distribution
- Capacity information
- Carbon intensity

### Analytics
- Visitor events (anonymized)
- Feedback for model training
- Performance metrics

## ML Components

### Personalization Model
- Predicts itinerary satisfaction
- Recommends POIs based on user profile
- Learns from user feedback

### Forecasting
- Predicts daily visitor numbers
- Identifies crowding patterns
- Suggests optimal visit times

### Carbon Optimization
- Estimates activity & transport carbon
- Suggests lower-emission alternatives
- Tracks carbon offset impact

## Future Enhancements

- Mobile app (React Native)
- Advanced AR implementation
- Real-time booking integration
- Multi-language support
- Seasonal demand modeling
- Heritage site impact assessment
- Community feedback integration
- Carbon credit marketplace

## Privacy & Data Protection

- Anonymized visitor event tracking
- User consent management
- GDPR compliance framework
- Data retention policies
- Secure authentication (JWT)

## Sustainability Metrics

- Total CO2e avoided (kg)
- Heritage sites protected
- Overtourism reduction %
- Visitor satisfaction ↑
- Carbon offset partnerships

---

*GreenPath: Making sustainable travel personal, accessible, and impactful.*
