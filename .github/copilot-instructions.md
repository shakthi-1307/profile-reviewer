# Profile Reviewer - Copilot Instructions

This is a full-stack application for analyzing GitHub, LeetCode, and LinkedIn profiles using Claude AI.

## Project Overview

- **Frontend**: React + Vite (runs on port 5173)
- **Backend**: FastAPI (runs on port 8000)
- **AI Engine**: Anthropic Claude API
- **Data Sources**: GitHub REST API, LeetCode GraphQL, LinkedIn PDF parsing

## Key Files Structure

```
backend/
  app/
    main.py - FastAPI application entry point
    routes/ - API endpoints (github, leetcode, linkedin)
    fetchers/ - Data fetching from external APIs
    ai/analyze.py - Claude AI integration
    models/ - Pydantic data models
    utils/ - Utility functions

frontend/
  src/
    App.jsx - Main React component
    api/client.js - Backend API client
    components/ - React components (platform-specific and shared)
    hooks/useAnalyze.js - Custom hook for analysis logic
```

## Setup Instructions

### Backend Setup
1. Create Python virtual environment: `python -m venv venv`
2. Activate: `source venv/bin/activate` (Windows: `venv\Scripts\activate`)
3. Install dependencies: `pip install -r requirements.txt`
4. Configure `.env` with ANTHROPIC_API_KEY
5. Run: `python run.py`

### Frontend Setup
1. Install dependencies: `npm install`
2. Run development server: `npm run dev`
3. Open `http://localhost:5173`

## Important Notes

- API keys are server-side only for security
- All external API calls happen in the backend
- Frontend uses only the FastAPI server as its backend
- CORS is enabled for development

## Development

- Both servers must run simultaneously
- Frontend dev server supports hot reload
- Backend automatically reloads with uvicorn --reload
- Check .env files for API key configuration

## Common Commands

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py
```

### Frontend
```bash
cd frontend
npm install
npm run dev
npm run build  # For production
```

## Troubleshooting

- **Ports in use**: Change ports in `.env` or vite.config.js
- **API errors**: Verify API keys are set in backend `.env`
- **CORS issues**: Check FastAPI CORS configuration in app/main.py
- **Dependencies**: Run `pip install -r requirements.txt` and `npm install`
