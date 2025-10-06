import type { TranscriptMeta, Metrics, Feedback } from "./types";

const BASE = "http://localhost:8000/api";

export async function uploadTranscript(text: string) {
  const res = await fetch(`${BASE}/transcripts`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
  });
  if (!res.ok) throw new Error("Upload failed");
  return res.json();
}

export async function listTranscripts(): Promise<TranscriptMeta[]> {
  const res = await fetch(`${BASE}/transcripts`);
  if (!res.ok) throw new Error("Failed to list");
  return res.json();
}

export async function getMetrics(id: string): Promise<{ id: string; metrics: Metrics; turns: any[] }> {
  const res = await fetch(`${BASE}/transcripts/${id}/metrics`);
  if (!res.ok) throw new Error("Failed to fetch metrics");
  return res.json();
}

export async function getFeedback(id: string): Promise<Feedback> {
  const res = await fetch(`${BASE}/transcripts/${id}/feedback`);
  if (!res.ok) throw new Error("Failed to fetch feedback");
  return res.json();
}
