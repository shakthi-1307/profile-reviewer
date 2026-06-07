import httpx
import os
from datetime import datetime, timedelta
from typing import Dict, Any, List
import logging

logger = logging.getLogger(__name__)

GITHUB_API_BASE = "https://api.github.com"


async def fetch_github_data(username: str) -> Dict[str, Any]:
    """
    Fetches complete GitHub profile data for a user.
    Calls GitHub REST API for user info, repos, and activity.
    """
    token = os.getenv("GITHUB_TOKEN", "")
    headers = {"Accept": "application/vnd.github.v3+json"}
    if token:
        headers["Authorization"] = f"token {token}"
    
    async with httpx.AsyncClient() as client:
        try:
            # Fetch user data
            user_resp = await client.get(
                f"{GITHUB_API_BASE}/users/{username}",
                headers=headers,
                timeout=10
            )
            user_resp.raise_for_status()
            user_data = user_resp.json()
            
            # Fetch repositories
            repos_resp = await client.get(
                f"{GITHUB_API_BASE}/users/{username}/repos",
                headers=headers,
                params={"per_page": 100, "sort": "stars", "direction": "desc"},
                timeout=10
            )
            repos_resp.raise_for_status()
            repos_data = repos_resp.json()
            
            # Fetch recent events for activity
            events_resp = await client.get(
                f"{GITHUB_API_BASE}/users/{username}/events/public",
                headers=headers,
                params={"per_page": 100},
                timeout=10
            )
            events_resp.raise_for_status()
            events_data = events_resp.json()
            
            return {
                "user": user_data,
                "repositories": repos_data,
                "events": events_data
            }
        
        except httpx.HTTPStatusError as e:
            logger.error(f"GitHub API error for user {username}: {e}")
            raise Exception(f"User not found or API error: {e.status_code}")
        except Exception as e:
            logger.error(f"Error fetching GitHub data: {e}")
            raise


def process_github_data(raw_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Processes raw GitHub API response into clean structured data.
    Calculates stats, language breakdown, and activity metrics.
    """
    user = raw_data["user"]
    repos = raw_data["repositories"]
    events = raw_data["events"]
    
    # Calculate primary languages
    language_count = {}
    for repo in repos:
        if repo.get("language"):
            language_count[repo["language"]] = language_count.get(repo["language"], 0) + 1
    
    primary_languages = dict(sorted(language_count.items(), key=lambda x: x[1], reverse=True)[:5])
    
    # Calculate total days since account creation
    created_at = datetime.fromisoformat(user["created_at"].replace("Z", "+00:00"))
    total_days = (datetime.now(created_at.tzinfo) - created_at).days
    
    # Calculate actual contribution days (unique days with activity)
    contribution_days = set()
    for event in events:
        if event.get("created_at"):
            event_date = datetime.fromisoformat(event["created_at"].replace("Z", "+00:00")).date()
            contribution_days.add(event_date)
    
    # If we have few events, fetch more data to get better estimate
    contribution_days_count = len(contribution_days)
    if contribution_days_count == 0:
        contribution_days_count = 0
    
    # Create a readable format: "X days active out of Y total days"
    days_active_formatted = f"{contribution_days_count}/{total_days}"
    
    # Clean repository data
    clean_repos = []
    for repo in repos[:20]:  # Top 20 repos
        clean_repos.append({
            "name": repo["name"],
            "description": repo.get("description", ""),
            "url": repo["html_url"],
            "stars": repo["stargazers_count"],
            "forks": repo["forks_count"],
            "language": repo.get("language", ""),
            "topics": repo.get("topics", [])
        })
    
    return {
        "username": user["login"],
        "user": {
            "name": user.get("name") or user["login"],
            "bio": user.get("bio") or "",
            "location": user.get("location") or "",
            "followers": user["followers"],
            "following": user["following"],
            "public_repos": user["public_repos"],
            "avatar_url": user["avatar_url"],
            "profile_url": user["html_url"],
            "company": user.get("company") or ""
        },
        "repositories": clean_repos,
        "days_active": days_active_formatted,
        "total_days": total_days,
        "contribution_days": contribution_days_count,
        "primary_languages": primary_languages,
        "total_stars": sum(repo["stargazers_count"] for repo in repos),
        "total_forks": sum(repo["forks_count"] for repo in repos)
    }
