import json
import os
from typing import Dict, Any
from anthropic import Anthropic
import logging

logger = logging.getLogger(__name__)

client = Anthropic()


async def analyze_github_profile(profile_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Sends GitHub profile data to Claude for AI analysis.
    Returns structured analysis with strengths, weaknesses, and verdict.
    """
    
    prompt = f"""
    Based on the following GitHub profile data, provide a professional analysis:
    
    Profile Data:
    - Username: {profile_data['username']}
    - Name: {profile_data['user']['name']}
    - Bio: {profile_data['user']['bio']}
    - Location: {profile_data['user']['location']}
    - Company: {profile_data['user']['company']}
    - Followers: {profile_data['user']['followers']}
    - Public Repos: {profile_data['user']['public_repos']}
    - Days Active: {profile_data['days_active']}
    - Total Stars: {profile_data['total_stars']}
    - Total Forks: {profile_data['total_forks']}
    - Primary Languages: {', '.join(profile_data['primary_languages'].keys())}
    - Top Repositories: {json.dumps([r['name'] for r in profile_data['repositories'][:5]], indent=2)}
    
    Provide analysis in this exact JSON format:
    {{
        "summary": "2-3 sentence professional summary of their experience and impact",
        "strong_sides": ["strength 1", "strength 2", "strength 3"],
        "weak_sides": ["area for improvement 1", "area for improvement 2"],
        "experience_level": "Junior/Mid-Level/Senior/Expert",
        "recruiter_verdict": "1-2 sentence assessment for recruiting purposes"
    }}
    
    Return ONLY valid JSON, no other text.
    """
    
    try:
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        response_text = message.content[0].text
        analysis = json.loads(response_text)
        return analysis
    
    except Exception as e:
        logger.error(f"Error analyzing GitHub profile: {e}")
        return {
            "summary": "Analysis unavailable",
            "strong_sides": [],
            "weak_sides": [],
            "experience_level": "Unknown",
            "recruiter_verdict": "Unable to generate analysis"
        }


async def analyze_leetcode_profile(profile_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Sends LeetCode profile data to Claude for AI analysis.
    """
    
    prompt = f"""
    Based on the following LeetCode profile data, provide a professional analysis:
    
    Profile Data:
    - Username: {profile_data['username']}
    - Real Name: {profile_data['user']['real_name']}
    - Ranking: {profile_data['user']['ranking']}
    - Reputation: {profile_data['user']['reputation']}
    - Problems Solved: {profile_data['problem_stats']['total_solved']}
    - Easy: {profile_data['problem_stats']['total_easy']}
    - Medium: {profile_data['problem_stats']['total_medium']}
    - Hard: {profile_data['problem_stats']['total_hard']}
    - Days Active: {profile_data['days_active']}
    - Badges: {', '.join(profile_data['badges'][:5])}
    
    Provide analysis in this exact JSON format:
    {{
        "summary": "2-3 sentence professional summary of their DSA and problem-solving skills",
        "strong_sides": ["strength 1", "strength 2", "strength 3"],
        "weak_sides": ["area for improvement 1", "area for improvement 2"],
        "skill_level": "Beginner/Intermediate/Advanced/Expert",
        "consistency": "Insight on their consistency and practice frequency",
        "recruiter_verdict": "1-2 sentence assessment for recruiting purposes"
    }}
    
    Return ONLY valid JSON, no other text.
    """
    
    try:
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        response_text = message.content[0].text
        analysis = json.loads(response_text)
        return analysis
    
    except Exception as e:
        logger.error(f"Error analyzing LeetCode profile: {e}")
        return {
            "summary": "Analysis unavailable",
            "strong_sides": [],
            "weak_sides": [],
            "skill_level": "Unknown",
            "consistency": "Unknown",
            "recruiter_verdict": "Unable to generate analysis"
        }


async def analyze_linkedin_profile(profile_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Sends LinkedIn profile data to Claude for AI analysis.
    """
    
    prompt = f"""
    Based on the following LinkedIn profile data, provide a professional analysis:
    
    Profile Data:
    - Name: {profile_data['user']['name']}
    - Headline: {profile_data['user']['headline']}
    - Location: {profile_data['user']['location']}
    - Bio: {profile_data['user']['bio']}
    - Experience Count: {len(profile_data['experience'])}
    - Education Count: {len(profile_data['education'])}
    - Skills: {', '.join(profile_data['skills'][:10])}
    
    Provide analysis in this exact JSON format:
    {{
        "summary": "2-3 sentence professional summary of their career and background",
        "strong_sides": ["strength 1", "strength 2", "strength 3"],
        "weak_sides": ["area for improvement 1", "area for improvement 2"],
        "career_trajectory": "Assessment of their career growth and progression",
        "recruiter_verdict": "1-2 sentence assessment for recruiting purposes"
    }}
    
    Return ONLY valid JSON, no other text.
    """
    
    try:
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        response_text = message.content[0].text
        analysis = json.loads(response_text)
        return analysis
    
    except Exception as e:
        logger.error(f"Error analyzing LinkedIn profile: {e}")
        return {
            "summary": "Analysis unavailable",
            "strong_sides": [],
            "weak_sides": [],
            "career_trajectory": "Unknown",
            "recruiter_verdict": "Unable to generate analysis"
        }
