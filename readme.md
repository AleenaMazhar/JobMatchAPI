
# JobMatchAPI – AI-Powered Job Matching Service

An AI-powered REST API that analyzes a candidate's CV against a job description using a locally hosted Large Language Model (LLM).

The API identifies matching skills, highlights missing skills, generates a match summary, and drafts a professional job application email.

## Features

- CV and job description analysis
- Matched skills identification
- Missing skills identification
- AI-generated match summary
- Professional application email generation
- Local LLM integration using Ollama
- FastAPI REST API
- Pydantic request and response validation
- Automated tests using pytest
- GitHub Actions CI workflow
- Docker containerization

## Tech Stack

- Python
- FastAPI
- Pydantic
- Ollama
- Qwen 2.5 (3B)
- HTTPX
- Pytest
- Docker
- GitHub Actions

## Project Structure

```text
JobMatchAPI/
│
├── app/
│   ├── services/
│   │   └── matcher.py
│   ├── config.py
│   ├── main.py
│   └── schemas.py
│
├── tests/
│   └── test_api.py
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.11 or later
- Ollama
- Docker (optional, for containerized deployment)

## Local Installation

### 1. Clone the repository

```bash
git clone https://github.com/AleenaMazhar/JobMatchAPI.git
cd JobMatchAPI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and start Ollama

Download Ollama from:

https://ollama.com/

Pull the model:

```bash
ollama pull qwen2.5:3b
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=qwen2.5:3b
```

### 6. Run the API

```bash
uvicorn app.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| POST | `/match` | Analyze CV and job description |

## Example Request

```json
{
  "job_description": "Looking for an AI Engineer with Python, FastAPI, REST APIs, Docker, and PostgreSQL experience.",
  "cv_text": "I have experience in Python, FastAPI, REST APIs, and LLM integration."
}
```

## Example Response

```json
{
  "matched_skills": [
    "Python",
    "FastAPI",
    "REST APIs"
  ],
  "missing_skills": [
    "Docker",
    "PostgreSQL"
  ],
  "match_summary": "The candidate has relevant experience with Python, FastAPI, and REST APIs but lacks Docker and PostgreSQL experience.",
  "draft_email": "Subject: Application for AI Engineer Position..."
}
```

## Docker Deployment

Build the Docker image:

```bash
docker build -t job-match-api .
```

Run the container:

```bash
docker run -p 8000:8000 -e OLLAMA_BASE_URL=http://host.docker.internal:11434 job-match-api
```

Note: Ollama must be running on the host machine. The container communicates with it through `host.docker.internal`.

Open the API documentation:

http://127.0.0.1:8000/docs

## Running Tests

Run the automated test suite:

```bash
pytest -v
```

GitHub Actions automatically runs tests on pushes and pull requests to the main and master branches.

## How It Works

1. The user submits a CV and job description.
2. FastAPI validates the input.
3. The application sends both texts to the locally hosted Qwen model through Ollama.
4. The model analyzes the candidate's skills against the job requirements.
5. The API returns structured JSON containing matched skills, missing skills, a summary, and a draft application email.

## Limitations

- Results depend on the quality of the CV and job description.
- AI-generated skill matching may not always be perfectly accurate.
- Ollama must be running for AI-powered matching.
- The application email should be reviewed before sending.

## Author

**Aleena Mazhar**

- GitHub: https://github.com/AleenaMazhar
- LinkedIn: https://www.linkedin.com/in/aleena-mazhar-51481125b/
