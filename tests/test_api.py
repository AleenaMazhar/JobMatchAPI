
from fastapi.testclient import TestClient

from app.main import app
from app.schemas import MatchResponse


client = TestClient(app)


SAMPLE_REQUEST = {
    "job_description": (
        "We need a Python developer with FastAPI, "
        "Docker and PostgreSQL experience."
    ),
    "cv_text": (
        "Python developer with FastAPI and "
        "REST API development experience."
    )
}


FAKE_RESPONSE = MatchResponse(
    matched_skills=["Python", "FastAPI"],
    missing_skills=["Docker", "PostgreSQL"],
    match_summary=(
        "The candidate has relevant Python backend skills "
        "but lacks some requested technologies."
    ),
    draft_email=(
        "Subject: Application for Python Developer\n\n"
        "Dear Hiring Team,\n"
        "I would like to apply for the Python Developer role.\n"
        "Best regards,\n[Your Name]"
    )
)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_job_match_success(monkeypatch):

    def fake_analyze_job_match(job_description, cv_text):
        return FAKE_RESPONSE

    monkeypatch.setattr(
        "app.main.analyze_job_match",
        fake_analyze_job_match
    )

    response = client.post("/match", json=SAMPLE_REQUEST)

    assert response.status_code == 200

    data = response.json()

    assert "Python" in data["matched_skills"]
    assert "Docker" in data["missing_skills"]
    assert data["draft_email"]


def test_invalid_request():
    response = client.post(
        "/match",
        json={
            "job_description": "Short",
            "cv_text": ""
        }
    )

    assert response.status_code == 422


def test_model_failure(monkeypatch):

    def fake_analyze_job_match(job_description, cv_text):
        raise RuntimeError("Ollama is unavailable")

    monkeypatch.setattr(
        "app.main.analyze_job_match",
        fake_analyze_job_match
    )

    response = client.post("/match", json=SAMPLE_REQUEST)

    assert response.status_code == 502
    assert "Ollama is unavailable" in response.json()["detail"]
