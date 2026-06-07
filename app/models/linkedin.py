from pydantic import BaseModel
from typing import List, Optional


class LinkedInAnalysisRequest(BaseModel):
    profile_data: str  # Base64 encoded PDF or JSON


class LinkedInExperience(BaseModel):
    title: str
    company: str
    duration: str
    description: Optional[str]


class LinkedInEducation(BaseModel):
    institution: str
    degree: str
    field: str
    graduation_date: Optional[str]


class LinkedInUser(BaseModel):
    name: str
    headline: Optional[str]
    location: Optional[str]
    bio: Optional[str]
    profile_picture_url: Optional[str]
    connections: Optional[int]


class LinkedInAnalysis(BaseModel):
    summary: str
    strong_sides: List[str]
    weak_sides: List[str]
    career_trajectory: str
    recruiter_verdict: str


class LinkedInResponse(BaseModel):
    username: str
    platform: str = "linkedin"
    user: LinkedInUser
    experience: List[LinkedInExperience]
    education: List[LinkedInEducation]
    skills: List[str]
    certifications: List[str]
    analysis: LinkedInAnalysis
