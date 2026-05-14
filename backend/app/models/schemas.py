from pydantic import BaseModel
from typing import List, Optional, Dict, Any


class UrlSubmission(BaseModel):
    urls: List[str]


class ScanResult(BaseModel):
    url: str

    title: str = ""

    overview: str = ""

    technologies: List[str] = []

    endpoints: List[str] = []

    javascript: List[str] = []

    keywords: List[str] = []

    cookies: List[Dict[str, Any]] = []

    requests: List[Dict[str, Any]] = []

    responses: List[Dict[str, Any]] = []

    secrets: List[str] = []

    risk: str = "LOW"

    error: Optional[str] = None