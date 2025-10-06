import os
import json
import asyncio
from typing import Optional

try:
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
except Exception:
    client = None

from app.core.config import settings

async def call_openai(prompt: str) -> dict:
    api_key = settings.OPENAI_API_KEY or os.getenv("OPENAI_API_KEY")
    if not api_key or not client:
        raise RuntimeError("OpenAI client not configured")

    def blocking_call():
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": "You are a concise sales coach. Return ONLY valid JSON with keys ai_feedback (string) and ai_score (int 0-10)."},
                {"role": "user", "content": prompt},
            ],
            max_tokens=400,
            temperature=0.2,
        )
        return resp

    loop = asyncio.get_event_loop()
    resp = await loop.run_in_executor(None, blocking_call)

    text = resp.choices[0].message.content
    try:
        return json.loads(text)
    except Exception:
        raise RuntimeError(f"LLM returned invalid JSON: {text}")

async def safe_get_feedback(transcript_text: str, metrics: dict) -> dict:
    prompt = f"Transcript:\n{transcript_text}\n\nMetrics:\n{json.dumps(metrics, indent=2)}\n\nReturn JSON with ai_feedback and ai_score (0-10). Provide 1-3 actionable suggestions."
    try:
        return await call_openai(prompt)
    except Exception as e:
        print("e:::", e)
        sales_pct = metrics.get("sales_pct", 0)
        qrate = metrics.get("question_rate_sales", 0)
        longest = metrics.get("longest_monologue_sales", 0)
        items = []
        score = 8
        if sales_pct > 70:
            items.append("Sales talks much more than prospect — try asking more questions and pausing.")
            score -= 2
        if qrate < 0.2:
            items.append("Increase open questions — aim for more discovery questions.")
            score -= 1
        if longest > 60:
            items.append("Cut long monologues; keep turns concise and check comprehension.")
            score -= 1
        if not items:
            items.append("Good balance — maintain the consultative approach.")
        return {"ai_feedback": " ".join(items), "ai_score": max(0, min(10, score))}
