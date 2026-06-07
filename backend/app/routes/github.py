from fastapi import APIRouter, HTTPException
from typing import Dict, Any
import logging

from ..models.github import GitHubAnalysisRequest, GitHubResponse, GitHubUser, GitHubAnalysis
from ..fetchers.github import fetch_github_data, process_github_data
from ..ai.analyze import analyze_github_profile

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/analyze/github", response_model=dict)
async def analyze_github(request: GitHubAnalysisRequest) -> Dict[str, Any]:
    """
    Analyzes a GitHub profile.
    1. Fetches data from GitHub API
    2. Processes raw data into clean format
    3. Sends to Claude for analysis
    4. Returns combined response
    """
    try:
        # Fetch real data from GitHub
        raw_github_data = await fetch_github_data(request.username)
        processed_data = process_github_data(raw_github_data)
        
        # Get Claude analysis
        analysis = await analyze_github_profile(processed_data)
        
        # Prepare response
        response = {
            "username": processed_data["username"],
            "platform": "github",
            "user": processed_data["user"],
            "repositories": processed_data["repositories"],
            "days_active": processed_data["days_active"],
            "primary_languages": processed_data["primary_languages"],
            "total_stars": processed_data["total_stars"],
            "total_forks": processed_data["total_forks"],
            "analysis": analysis
        }
        
        return response
    
    except Exception as e:
        logger.error(f"Error analyzing GitHub profile: {e}")
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
