export type Turn = { role: "sales" | "prospect"; text: string; word_count: number };
export type TranscriptMeta = { id: string; uploaded_at: string; chars?: number };
export type Metrics = {
  sales_words: number;
  prospect_words: number;
  sales_pct: number;
  prospect_pct: number;
  longest_monologue_sales: number;
  num_turns_sales: number;
  num_turns_prospect: number;
  question_rate_sales?: number;
};
export type Feedback = { ai_feedback: string; ai_score?: number };
