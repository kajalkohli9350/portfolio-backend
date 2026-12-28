import json
import os
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from email_validator import EmailNotValidError, validate_email
from fastapi import BackgroundTasks, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field

from . import data
from .mailer import send_contact_notification

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

app = FastAPI(title="Kajal Kohli Portfolio API", version="1.0.0")

origins = [o.strip().rstrip("/") for o in os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

MESSAGES_FILE = Path(os.getenv("MESSAGES_FILE", Path(__file__).resolve().parent.parent / "messages.jsonl"))


# ---------- Schemas ----------
class ScoreIn(BaseModel):
    liquidity: int = Field(ge=0, le=100)
    solvency: int = Field(ge=0, le=100)
    profitability: int = Field(ge=0, le=100)
    leverage_health: int = Field(ge=0, le=100)


class ScoreOut(BaseModel):
    score: int
    verdict: str


class QuizAnswerIn(BaseModel):
    question: int = Field(ge=0)
    choice: int = Field(ge=0)


class QuizAnswerOut(BaseModel):
    correct: bool
    answer: int
    feedback: str


class ContactIn(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    message: str = Field(min_length=1, max_length=2000)


# ---------- Routes ----------
@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/content")
def content():
    """Everything the page needs in one request (quiz answers stripped)."""
    quiz_public = [{k: v for k, v in q.items() if k not in ("answer", "explain")} for q in data.QUIZ]
    return {
        "profile": data.PROFILE,
        "qa": [{"label": q["label"]} for q in data.QA],
        "stages": data.STAGES,
        "quiz": quiz_public,
        "layers": data.LAYERS,
        "projects": data.PROJECTS,
        "notes": data.NOTES,
        "experience": data.EXPERIENCE,
        "sliders": data.SLIDER_LABELS,
    }


@app.get("/api/ask/{index}")
def ask(index: int):
    if not 0 <= index < len(data.QA):
        raise HTTPException(404, "Unknown question")
    return {"answer": data.QA[index]["answer"]}


@app.post("/api/health-score", response_model=ScoreOut)
def health_score(body: ScoreIn):
    # Demo values, equal weights.
    score = round((body.liquidity + body.solvency + body.profitability + body.leverage_health) / 4)
    verdict = "Strong" if score >= 75 else "Moderate" if score >= 50 else "Needs attention"
    return ScoreOut(score=score, verdict=verdict)


@app.post("/api/quiz/answer", response_model=QuizAnswerOut)
def quiz_answer(body: QuizAnswerIn):
    if body.question >= len(data.QUIZ):
        raise HTTPException(404, "Unknown question")
    q = data.QUIZ[body.question]
    if body.choice >= len(q["options"]):
        raise HTTPException(422, "Invalid choice")
    correct = body.choice == q["answer"]
    prefix = "Correct. " if correct else f"Not quite. The answer is: {q['options'][q['answer']]}. "
    return QuizAnswerOut(correct=correct, answer=q["answer"], feedback=prefix + q["explain"])


@app.post("/api/contact", status_code=201)
def contact(body: ContactIn, background: BackgroundTasks):
    # Rejects domains that cannot receive mail. It cannot tell whether the mailbox itself exists.
    try:
        validate_email(body.email, check_deliverability=True)
    except EmailNotValidError:
        raise HTTPException(422, "This email address cannot receive mail")
    record = {**body.model_dump(), "received_at": datetime.now(timezone.utc).isoformat()}
    MESSAGES_FILE.parent.mkdir(parents=True, exist_ok=True)
    with MESSAGES_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
    background.add_task(send_contact_notification, body.name, body.email, body.message)
    return {"ok": True}
