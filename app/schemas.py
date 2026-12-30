
from pydantic import BaseModel, Field


class MatchRequest(BaseModel):
    job_description: str = Field(
        min_length=20,
        description="Full job description"
    )

    cv_text: str = Field(
        min_length=20,
        description="Candidate CV text"
    )


class MatchResponse(BaseModel):
    matched_skills: list[str]
    missing_skills: list[str]
    match_summary: str
    draft_email: str
