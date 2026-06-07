from fastapi import APIRouter, HTTPException
from typing import Dict, Any
import logging

from ..models.linkedin import LinkedInAnalysisRequest
from ..fetchers.linkedin import fetch_linkedin_data, process_linkedin_data
from ..ai.analyze import analyze_linkedin_profile

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/analyze/linkedin", response_model=dict)
async def analyze_linkedin(request: LinkedInAnalysisRequest) -> Dict[str, Any]:
    """
    Analyzes a LinkedIn profile from PDF data.
    1. Parses LinkedIn PDF
    2. Processes data into clean format
    3. Sends to Claude for analysis
    4. Returns combined response
    """
    try:
        # Parse LinkedIn PDF
        raw_linkedin_data = await fetch_linkedin_data(request.profile_data)
        processed_data = process_linkedin_data(raw_linkedin_data)
        
        # Get Claude analysis
        analysis = await analyze_linkedin_profile(processed_data)
        
        # Prepare response
        response = {
            "username": processed_data["username"],
            "platform": "linkedin",
            "user": processed_data["user"],
            "experience": processed_data["experience"],
            "education": processed_data["education"],
            "skills": processed_data["skills"],
            "certifications": processed_data["certifications"],
            "analysis": analysis
        }
        
        return response
    
    except Exception as e:
        logger.error(f"Error analyzing LinkedIn profile: {e}")
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
