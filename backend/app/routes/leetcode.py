from fastapi import APIRouter, HTTPException
from typing import Dict, Any
import logging

from ..models.leetcode import LeetCodeAnalysisRequest
from ..fetchers.leetcode import fetch_leetcode_data, process_leetcode_data
from ..ai.analyze import analyze_leetcode_profile

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/analyze/leetcode", response_model=dict)
async def analyze_leetcode(request: LeetCodeAnalysisRequest) -> Dict[str, Any]:
    """
    Analyzes a LeetCode profile.
    1. Fetches data from LeetCode GraphQL API
    2. Processes raw data into clean format
    3. Sends to Claude for analysis
    4. Returns combined response
    """
    try:
        # Fetch real data from LeetCode
        raw_leetcode_data = await fetch_leetcode_data(request.username)
        processed_data = process_leetcode_data(raw_leetcode_data)
        
        # Get Claude analysis
        analysis = await analyze_leetcode_profile(processed_data)
        
        # Prepare response
        response = {
            "username": processed_data["username"],
            "platform": "leetcode",
            "user": processed_data["user"],
            "problem_stats": processed_data["problem_stats"],
            "badges": processed_data["badges"],
            "days_active": processed_data["days_active"],
            "analysis": analysis
        }
        
        return response
    
    except Exception as e:
        logger.error(f"Error analyzing LeetCode profile: {e}")
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
