from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from app.models.transcript import Transcript
from app.utils.parser import parse_transcript
from app.utils.metrics import compute_metrics
from typing import List, Optional
import json

async def create_transcript(db: AsyncSession, text: str) -> Transcript:
    turns = parse_transcript(text)
    tr = Transcript(original_text=text, turns_json=json.dumps(turns))
    db.add(tr)
    await db.commit()
    await db.refresh(tr)
    return tr

async def get_transcript(db: AsyncSession, tid: str) -> Optional[Transcript]:
    q = select(Transcript).where(Transcript.id == tid)
    res = await db.execute(q)
    return res.scalar_one_or_none()

async def list_transcripts(db: AsyncSession) -> List[Transcript]:
    q = select(Transcript).order_by(Transcript.created_at.desc())
    res = await db.execute(q)
    return res.scalars().all()

def transcript_turns_from_model(tr: Transcript) -> List[dict]:
    return json.loads(tr.turns_json)

def compute_metrics_for_model(tr: Transcript) -> dict:
    turns = transcript_turns_from_model(tr)
    return compute_metrics(turns)
