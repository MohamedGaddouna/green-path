# 🚀 Push to GitHub - Quick Instructions

Your GreenPath code is ready to push! Follow these steps:

## Step 1: Create a GitHub Repository
1. Go to https://github.com/new
2. Name it: `greenpath-tunisia`
3. Choose "Public"
4. Click "Create repository"

## Step 2: Add Remote & Push

Copy and paste these commands:

```bash
cd "d:\comptition\green path"
git remote add origin https://github.com/YOUR_USERNAME/greenpath-tunisia.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## What's Included:
- ✅ 10 Tunisian cities with attractions
- ✅ Backend API (FastAPI) on port 8001
- ✅ Frontend with sidebar UI
- ✅ 60+ activities across all cities
- ✅ AI-powered itinerary generation
- ✅ Carbon emission tracking
- ✅ Sustainable travel planning

## Current Status:
- Backend: http://localhost:8001
- Frontend: http://localhost:3000/index.html
- API Docs: http://localhost:8001/docs

## Quick Test:
```bash
curl http://localhost:8001/api/v1/destination/1
```

Good luck! 🌍
