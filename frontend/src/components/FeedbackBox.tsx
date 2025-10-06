import React from "react";
import type { Feedback } from "../types";

export default function FeedbackBox({ feedback }:{ feedback: Feedback }) {
  return (
    <div style={{border:"1px solid #eef2ff", padding:12, borderRadius:8}}>
      <div style={{display:"flex", justifyContent:"space-between"}}>
        <strong>AI feedback</strong>
        <div className="small">Score: {feedback.ai_score ?? "—"}/10</div>
      </div>
      <div style={{marginTop:8}}>{feedback.ai_feedback}</div>
    </div>
  );
}
