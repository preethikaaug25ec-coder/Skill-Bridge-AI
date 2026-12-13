from dataclasses import dataclass, field
from typing import List


@dataclass
class UserProfile:
    id: int | None = None
    full_name: str = ""
    age: int | None = None
    education: str = ""
    location: str = ""
    preferred_work_location: str = ""
    skills: List[str] = field(default_factory=list)
    experience_level: str = ""
    years_experience: float = 0.0
    availability: str = ""
    interests: List[str] = field(default_factory=list)
    opportunity_preference: str = "Employment"
    expected_income: str = ""
    work_type: str = "Local"
    profile_summary: str = ""


@dataclass
class Opportunity:
    id: int | None = None
    title: str = ""
    category: str = ""
    organization: str = ""
    description: str = ""
    location: str = ""
    remote_available: bool = False
    required_skills: List[str] = field(default_factory=list)
    preferred_skills: List[str] = field(default_factory=list)
    minimum_experience: int = 0
    education_requirement: str = ""
    availability: str = "Full-time"
    income_range: str = ""
    eligibility: str = ""
    benefits: str = ""
    application_deadline: str = ""
    contact_info: str = ""
    work_type: str = "Local"
