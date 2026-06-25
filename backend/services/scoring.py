from __future__ import annotations

import joblib
import pandas as pd
from pathlib import Path
from backend.core.config import MODEL_PATH, MODEL_VERSION
from app.schemas import FraudEvent


class FraudScoringService:
    def __init__(self) -> None:
        model_file = Path(MODEL_PATH)
        if model_file.exists():
            self.model = joblib.load(model_file)
        else:
            self.model = None

    def _build_features(self, event: FraudEvent) -> pd.DataFrame:
        # Temporary feature builder for MVP.
        # Later we will replace this with a proper feature pipeline.
        features = {
            "amount": event.amount,
            "country_known": 0 if event.country is None else 1,
            "merchant_known": 0 if event.merchant_category is None else 1,
            "has_metadata": 0 if not event.metadata else 1,
        }
        return pd.DataFrame([features])

    def score(self, event: FraudEvent) -> dict:
        if self.model is None:
            # fallback demo scoring until model is trained
            risk_score = min(0.99, round(event.amount / 10000, 4))
        else:
            X = self._build_features(event)
            proba = self.model.predict_proba(X)[0][1]
            risk_score = float(round(proba, 4))

        if risk_score >= 0.85:
            level = "high"
        elif risk_score >= 0.55:
            level = "medium"
        else:
            level = "low"

        return {
            "transaction_id": event.transaction_id,
            "risk_score": risk_score,
            "risk_level": level,
            "model_version": MODEL_VERSION,
        }