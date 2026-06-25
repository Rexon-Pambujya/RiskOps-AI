from typing import Optional, Dict, Any
from pydantic import BaseModel, Field


class FraudEvent(BaseModel):
    transaction_id: str
    user_id: str
    amount: float = Field(gt=0)
    device_id: str
    ip_address: str
    timestamp: str
    country: Optional[str] = None
    merchant_category: Optional[str] = None
    metadata: Dict[str, Any] = {}
    

class FraudScoreResponse(BaseModel):
    transaction_id: str
    risk_score: float
    risk_level: str
    model_version: str
    explanation: Optional[str] = None