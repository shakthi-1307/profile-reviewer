from pydantic import BaseModel
from typing import List, Optional


class LeetCodeAnalysisRequest(BaseModel):
    username: str


class ProblemStats(BaseModel):
    total_solved: int
    total_easy: int
    total_medium: int
    total_hard: int
    acceptance_rate: float


class LeetCodeUser(BaseModel):
    username: str
    avatar_url: Optional[str]
    real_name: Optional[str]
    bio: Optional[str]
    location: Optional[str]
    ranking: int
    reputation: int


class LeetCodeAnalysis(BaseModel):
    summary: str
    strong_sides: List[str]
    weak_sides: List[str]
    skill_level: str
    consistency: str
    recruiter_verdict: str


class LeetCodeResponse(BaseModel):
    username: str
    platform: str = "leetcode"
    user: LeetCodeUser
    problem_stats: ProblemStats
    badges: List[str]
    days_active: int
    preferred_language: Optional[str]
    analysis: LeetCodeAnalysis
