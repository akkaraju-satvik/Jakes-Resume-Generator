from pydantic import BaseModel
from typing import List, Dict, Optional

class Experience(BaseModel):
    company: str
    role: str
    start_date: Optional[str]
    end_date: Optional[str]
    description: Optional[List[str]]
    location: Optional[str]

class Education(BaseModel):
    institution: str
    degree: Optional[str]
    start_year: Optional[str]
    end_year: Optional[str]
    location: Optional[str]
    
class Project(BaseModel):
    name: str
    description: Optional[List[str]]
    technologies: Optional[List[str]]
    link: Optional[str]

class Resume(BaseModel):
    name: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    website: Optional[str]
    skills: Dict[str, List[str]] = {}
    experience: List[Experience]
    education: List[Education]
    projects: List[Project]
    