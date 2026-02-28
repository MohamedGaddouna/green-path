# GreenPath Backend - Startup

To run the backend:

```bash
cd backend
pip install -r requirements.txt
python app/main.py
```

The API will be available at http://localhost:8000
API documentation: http://localhost:8000/api/docs

## Environment Setup

Create a `.env` file in the backend directory:

```
DATABASE_URL=postgresql://greenpath:greenpath@localhost:5432/greenpath
SECRET_KEY=your-secret-key-here
DEBUG=True
```

## Database Setup

Ensure PostgreSQL is running:

```bash
# Create database
createdb greenpath
```

## API Endpoints

- `POST /api/v1/user/register` - User registration
- `POST /api/v1/user/onboard/{user_id}` - User preference onboarding
- `GET /api/v1/user/{user_id}` - Get user details
- `POST /api/v1/itinerary/generate` - Generate personalized itinerary
- `GET /api/v1/itinerary/{itinerary_id}` - Get itinerary
- `POST /api/v1/itinerary/{itinerary_id}/suggestions` - Get crowding suggestions
- `GET /api/v1/destination/{destination_id}` - Get destination info
- `GET /api/v1/destination/{destination_id}/heatmap` - Get visitor heatmap
- `GET /api/v1/destination/{destination_id}/forecast` - Get visitor forecast
- `POST /api/v1/feedback/` - Submit feedback
