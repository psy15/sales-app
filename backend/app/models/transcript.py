from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
import uuid

class Transcript(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True, index=True)
    original_text: str
    turns_json: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
