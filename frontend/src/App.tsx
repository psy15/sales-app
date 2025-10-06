import React, { useEffect, useState } from "react";
import { uploadTranscript, listTranscripts, getMetrics, getFeedback } from "./api";
import type { TranscriptMeta, Metrics, Feedback } from "./types";
import MetricsTable from "./components/MetricsTable";
import RadarChartView from "./components/RadarChart";
import FeedbackBox from "./components/FeedbackBox";

export default function App() {
  const [text, setText] = useState<string>("");
  const [list, setList] = useState<TranscriptMeta[]>([]);
  const [selected, setSelected] = useState<string | null>(null);
  const [metrics, setMetrics] = useState<Metrics | null>(null);
  const [feedback, setFeedback] = useState<Feedback | null>(null);
  const [loading, setLoading] = useState(false);

  async function refreshList() {
    try {
      const r = await listTranscripts();
      setList(r);
    } catch (e) {
      console.error(e);
    }
  }

  useEffect(() => { refreshList(); }, []);

  async function handleUpload() {
    if (!text.trim()) return alert("Paste a transcript first.");
    setLoading(true);
    try {
      await uploadTranscript(text);
      setText("");
      await refreshList();
      alert("Uploaded!");
    } catch (e) {
      alert(String(e));
    } finally { setLoading(false); }
  }

  async function handleSelect(id: string) {
    setSelected(id);
    setMetrics(null);
    setFeedback(null);
    try {
      const m = await getMetrics(id);
      setMetrics(m.metrics);
    } catch (e) {
      console.error(e);
      alert("Failed to fetch metrics");
    }
  }

  async function handleEvaluate() {
    if (!selected) return;
    setLoading(true);
    try {
      if (!metrics) {
        const m = await getMetrics(selected);
        setMetrics(m.metrics);
      }
      const f = await getFeedback(selected);
      setFeedback(f);
    } catch (e) {
      alert(String(e));
    } finally { setLoading(false); }
  }

  return (
    <div className="app">
      <div>
        <div className="card">
          <div className="header">
            <h3>Upload transcript</h3>
            <div className="small">Paste text like `Sales: ... Prospect: ...`</div>
          </div>
          <textarea value={text} onChange={(e)=>setText(e.target.value)} />
          <div style={{marginTop:8}}>
            <button className="btn" onClick={handleUpload} disabled={loading}>Upload</button>
            <button style={{marginLeft:8}} onClick={refreshList}>Refresh</button>
          </div>
        </div>

        <div style={{height:16}} />

        <div className="card">
          <h4>Transcripts</h4>
          <div className="small">Click to view metrics</div>
          <div style={{marginTop:12}}>
            {list.length === 0 && <div className="small">No transcripts yet.</div>}
            {list.map(t => (
              <div key={t.id} className="list-item" onClick={()=>handleSelect(t.id)}>
                <div style={{display:"flex", justifyContent:"space-between"}}>
                  <div>{t.id.slice(0,8)}</div>
                  <div className="small">{new Date(t.uploaded_at).toLocaleString()}</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      <div>
        <div className="card">
          <div style={{display:"flex", justifyContent:"space-between", alignItems:"center"}}>
            <h3>Details</h3>
            <div>
              <button className="btn" onClick={handleEvaluate} disabled={!selected || loading}>Evaluate</button>
            </div>
          </div>

          {!selected && <div className="small">Select a transcript on the left to see metrics and feedback.</div>}

          {metrics && (
            <div style={{marginTop:12}}>
              <MetricsTable metrics={metrics} />
              <div style={{height:16}} />
              <RadarChartView metrics={metrics} />
            </div>
          )}

          {feedback && (
            <div style={{marginTop:12}}>
              <FeedbackBox feedback={feedback} />
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
