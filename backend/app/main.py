from fastapi import FastAPI
from app.schemas import FraudEvent, FraudScoreResponse
from backend.services.scoring import FraudScoringService
from backend.core.config import APP_NAME

app = FastAPI(title=APP_NAME, version="0.1.0")
scoring_service = FraudScoringService()


@app.get("/health")
def health():
    return {"status": "ok", "service": APP_NAME}


@app.post("/score", response_model=FraudScoreResponse)
def score_event(event: FraudEvent):
    result = scoring_service.score(event)
    return result