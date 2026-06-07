import httpx
from typing import Dict, Any
import logging
import json
from datetime import datetime

logger = logging.getLogger(__name__)

LEETCODE_GRAPHQL_URL = "https://leetcode.com/graphql"


async def fetch_leetcode_data(username: str) -> Dict[str, Any]:
    """
    Fetches LeetCode profile data using GraphQL API.
    """
    
    query = {
        "operationName": "getUserProfile",
        "variables": {"username": username},
        "query": """
        query getUserProfile($username: String!) {
            allQuestionsCount {
                difficulty
                count
            }
            matchedUser(username: $username) {
                username
                profile {
                    userAvatar
                    realName
                    aboutMe
                    location
                    ranking
                    reputation
                }
                submitStatsGlobal {
                    acSubmissionNum {
                        difficulty
                        count
                        submissions
                    }
                }
                badges {
                    id
                    displayName
                    medal {
                        configs {
                            badgeCategory
                            badgeName
                        }
                    }
                }
            }
        }
        """
    }
    
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.post(
                LEETCODE_GRAPHQL_URL,
                json=query,
                timeout=15,
                headers={
                    "Content-Type": "application/json",
                    "Referer": "https://leetcode.com",
                }
            )
            resp.raise_for_status()
            data = resp.json()
            
            # Check for errors in GraphQL response
            if data.get("errors"):
                error_msg = data["errors"][0].get("message", "Unknown error")
                raise Exception(f"LeetCode API error: {error_msg}")
            
            if not data.get("data") or not data["data"].get("matchedUser"):
                raise Exception(f"User '{username}' not found on LeetCode")
            
            return data["data"]
        
        except httpx.HTTPStatusError as e:
            logger.error(f"LeetCode API HTTP error: {e.status_code}")
            raise Exception(f"LeetCode API error: {e.status_code}")
        except Exception as e:
            logger.error(f"Error fetching LeetCode data: {e}")
            raise


def process_leetcode_data(raw_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Processes raw LeetCode GraphQL response into clean structured data.
    """
    
    matched_user = raw_data.get("matchedUser", {})
    profile = matched_user.get("profile", {})
    stats = matched_user.get("submitStatsGlobal", {}).get("acSubmissionNum", [])
    
    # Count solved problems by difficulty
    easy = 0
    medium = 0
    hard = 0
    total = 0
    
    for stat in stats:
        difficulty = stat.get("difficulty", "").lower()
        count = stat.get("count", 0)
        total += count
        
        if difficulty == "easy":
            easy = count
        elif difficulty == "medium":
            medium = count
        elif difficulty == "hard":
            hard = count
    
    # Get badges
    badges = matched_user.get("badges", [])
    badge_names = [
        b.get("displayName", "") for b in badges
        if b.get("displayName")
    ]
    
    # Calculate approximate days active (using reputation as proxy)
    reputation = profile.get("reputation", 0)
    ranking = profile.get("ranking", 0)
    
    # Rough estimate: if they have reputation, estimate days active
    # Every active day roughly = 10-20 reputation, this is very approximate
    if reputation > 0:
        estimated_days = max(1, reputation // 15)
    else:
        estimated_days = 0
    
    return {
        "username": matched_user.get("username", ""),
        "user": {
            "username": matched_user.get("username", ""),
            "avatar_url": profile.get("userAvatar", ""),
            "real_name": profile.get("realName", ""),
            "bio": profile.get("aboutMe", ""),
            "location": profile.get("location", ""),
            "ranking": ranking,
            "reputation": reputation
        },
        "problem_stats": {
            "total_solved": total,
            "total_easy": easy,
            "total_medium": medium,
            "total_hard": hard,
            "acceptance_rate": 0.0
        },
        "badges": badge_names,
        "days_active": estimated_days,
        "preferred_language": ""
    }
