from pydantic import BaseModel, Field
from typing import Optional

class AnalysisRequest(BaseModel):
    sector: str = Field(..., min_length=2, max_length=50, description="Sector name to analyze")

class AnalysisResponse(BaseModel):
    sector: str
    report: str
    status: str = "success"

class ErrorResponse(BaseModel):
    detail: str