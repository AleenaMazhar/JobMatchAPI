
from fastapi import FastAPI, HTTPException

from app.schemas import MatchRequest, MatchResponse
from app.services.matcher import analyze_job_match


app = FastAPI(
    title="Job Match API",
    description="An AI-powered API for matching CVs with job descriptions.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Job Match API",
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/match", response_model=MatchResponse)
def match_job(request: MatchRequest):

    try:
        result = analyze_job_match(
            job_description=request.job_description,
            cv_text=request.cv_text
        )

        return result

    except RuntimeError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        ) from error
