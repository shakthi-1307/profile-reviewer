import re


def detect_platform(input_str: str) -> str:
    """
    Detects which platform the input belongs to.
    Returns: "github", "leetcode", "linkedin", or "unknown"
    """
    input_lower = input_str.lower()
    
    if "github" in input_lower or input_lower.startswith("github.com"):
        return "github"
    elif "leetcode" in input_lower or input_lower.startswith("leetcode.com"):
        return "leetcode"
    elif "linkedin" in input_lower or input_lower.startswith("linkedin.com"):
        return "linkedin"
    else:
        return "unknown"


def extract_username(input_str: str, platform: str) -> str:
    """
    Extracts clean username from various URL formats.
    Handles formats like:
    - https://github.com/username
    - github.com/username
    - just "username"
    """
    # Remove common URL prefixes
    cleaned = input_str.replace("https://", "").replace("http://", "").replace("www.", "")
    
    # Remove trailing slashes
    cleaned = cleaned.rstrip("/")
    
    if platform == "github":
        # github.com/username → username
        if "github.com/" in cleaned:
            username = cleaned.split("github.com/")[-1].split("/")[0]
        else:
            username = cleaned.split("/")[0]
    elif platform == "leetcode":
        # leetcode.com/u/username → username
        if "leetcode.com/" in cleaned:
            parts = cleaned.split("leetcode.com/")[-1].split("/")
            username = parts[-1] if parts[-1] else parts[0]
        else:
            username = cleaned.split("/")[0]
    elif platform == "linkedin":
        # linkedin.com/in/username → username
        if "linkedin.com/" in cleaned:
            parts = cleaned.split("linkedin.com/")[-1].split("/")
            username = parts[-1] if parts[-1] else parts[0]
        else:
            username = cleaned.split("/")[0]
    else:
        username = cleaned
    
    return username.strip()
