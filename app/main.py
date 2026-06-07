from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

from .routes import github, leetcode, linkedin

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Profile Reviewer API",
    description="Analyzes GitHub, LeetCode, and LinkedIn profiles using Claude AI",
    version="1.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include route handlers
app.include_router(github.router)
app.include_router(leetcode.router)
app.include_router(linkedin.router)


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "ok"}


@app.get("/")
async def root():
    """API root endpoint"""
    return {
        "message": "Profile Reviewer API",
        "endpoints": {
            "github": "POST /analyze/github",
            "leetcode": "POST /analyze/leetcode",
            "linkedin": "POST /analyze/linkedin",
            "health": "GET /health"
        }
    }
