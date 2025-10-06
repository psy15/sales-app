from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlmodel.ext.asyncio.session import AsyncSession
from app.db.session import get_session
from app.schemas.transcript import (
    TranscriptCreate,
    TranscriptListItem,
    TranscriptRead,
    MetricsOut,
    FeedbackOut,
)
from app.services.transcript_service import (
    create_transcript,
    get_transcript,
    list_transcripts,
    compute_metrics_for_model,
    transcript_turns_from_model,
)
from app.llm.client import safe_get_feedback

router = APIRouter()

@router.post("/transcripts", status_code=201)
async def api_create_transcript(payload: TranscriptCreate, db: AsyncSession = Depends(get_session)):
    if not payload.text.strip():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Empty transcript")
    tr = await create_transcript(db, payload.text)
    return {"id": tr.id, "uploaded_at": tr.created_at.isoformat(), "turns": len(transcript_turns_from_model(tr))}

@router.get("/transcripts", response_model=List[TranscriptListItem])
async def api_list_transcripts(db: AsyncSession = Depends(get_session)):
    rows = await list_transcripts(db)
    return [{"id": r.id, "created_at": r.created_at, "chars": len(r.original_text)} for r in rows]

@router.get("/transcripts/{tid}/metrics")
async def api_get_metrics(tid: str, db: AsyncSession = Depends(get_session)):
    tr = await get_transcript(db, tid)
    if not tr:
        raise HTTPException(status_code=404, detail="Transcript not found")
    metrics = compute_metrics_for_model(tr)
    return {"id": tid, "metrics": metrics, "turns": transcript_turns_from_model(tr)}

@router.get("/transcripts/{tid}/feedback", response_model=FeedbackOut)
async def api_get_feedback(tid: str, db: AsyncSession = Depends(get_session)):
    tr = await get_transcript(db, tid)
    if not tr:
        raise HTTPException(status_code=404, detail="Transcript not found")
    metrics = compute_metrics_for_model(tr)
    feedback = await safe_get_feedback(tr.original_text, metrics)
    if "ai_feedback" not in feedback or "ai_score" not in feedback:
        raise HTTPException(status_code=500, detail="LLM did not return expected feedback")
    return {"ai_feedback": feedback["ai_feedback"], "ai_score": int(feedback["ai_score"]) }
