from pydantic import BaseModel
from typing import List, Optional


class GitHubAnalysisRequest(BaseModel):
    username: str


class GitHubRepository(BaseModel):
    name: str
    description: Optional[str]
    url: str
    stars: int
    forks: int
    language: Optional[str]
    topics: List[str] = []


class GitHubUser(BaseModel):
    name: Optional[str]
    bio: Optional[str]
    location: Optional[str]
    followers: int
    following: int
    public_repos: int
    avatar_url: str
    profile_url: str
    company: Optional[str]


class GitHubAnalysis(BaseModel):
    summary: str
    strong_sides: List[str]
    weak_sides: List[str]
    experience_level: str
    recruiter_verdict: str


class GitHubResponse(BaseModel):
    username: str
    platform: str = "github"
    user: GitHubUser
    repositories: List[GitHubRepository]
    days_active: int
    primary_languages: dict
    analysis: GitHubAnalysis
