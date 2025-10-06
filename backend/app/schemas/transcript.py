from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class Turn(BaseModel):
    role: str
    text: str
    word_count: int

class TranscriptCreate(BaseModel):
    text: str

class TranscriptListItem(BaseModel):
    id: str
    created_at: datetime
    chars: int

class TranscriptRead(BaseModel):
    id: str
    original_text: str
    turns: List[Turn]
    created_at: datetime

class MetricsOut(BaseModel):
    sales_words: int
    prospect_words: int
    sales_pct: float
    prospect_pct: float
    longest_monologue_sales: int
    num_turns_sales: int
    num_turns_prospect: int
    question_rate_sales: float

class FeedbackOut(BaseModel):
    ai_feedback: str
    ai_score: Optional[int]
