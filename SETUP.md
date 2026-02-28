# Installation & Setup Guide

## Prerequisites

- Python 3.9+
- Node.js 16+
- PostgreSQL 12+
- Git

## Quick Start

### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env with your PostgreSQL credentials
nano .env

# Initialize database
python init_db.py

# Run backend
python app/main.py
```

Backend will be available at: http://localhost:8000
API Documentation: http://localhost:8000/api/docs

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local (optional, uses defaults)
echo "VITE_API_URL=http://localhost:8000/api/v1" > .env.local

# Run development server
npm run dev
```

Frontend will be available at: http://localhost:3000

## Docker Setup (Alternative)

```bash
# Build and run all services
docker-compose up -d

# Check services
docker-compose ps

# View logs
docker-compose logs -f
```

Access:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/api/docs

### Database Access

```bash
# Connect to PostgreSQL
psql -U greenpath -d greenpath -h localhost

# Or using Docker
docker-compose exec postgres psql -U greenpath -d greenpath
```

## Development Workflow

### Backend
- Models: `backend/app/models/`
- APIs: `backend/app/api/`
- Services: `backend/app/services/`
- Hot reload: enabled by default

### Frontend
- Components: `frontend/src/components/`
- Pages: `frontend/src/pages/`
- Services: `frontend/src/services/`
- Hot reload: enabled by default

## Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## Building for Production

### Backend
```bash
cd backend
pip install -r requirements.txt
gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker
```

### Frontend
```bash
cd frontend
npm run build
# dist/ folder contains production build
```

## Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://greenpath:greenpath@localhost:5432/greenpath
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_ORIGINS=https://yourdomain.com
```

### Frontend (.env.local)
```
VITE_API_URL=https://api.yourdomain.com
```

## Troubleshooting

### Database Connection Error
```bash
# Check PostgreSQL is running
psql --version

# Create database
createdb greenpath

# Test connection
psql -U greenpath -d greenpath -h localhost
```

### Port Already in Use
```bash
# Backend (change port in main.py)
python app/main.py --port 8001

# Frontend
npm run dev -- --port 3001
```

### Module Not Found Errors
```bash
# Ensure virtual environment is activated
# Reinstall dependencies
pip install -r requirements.txt
```

## API Documentation

Once backend is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Support

For issues and questions, refer to:
- [Main README](../README.md)
- Backend README: [backend/README.md](../backend/README.md)
- Frontend README: [frontend/README.md](../frontend/README.md)
