# Sales Conversation Evaluator

Analyze sales call transcripts, calculate conversation metrics, and get AI-driven feedback.

---

## Features

- Upload `.txt` transcripts
- Metrics:
  - `% talk time` (Sales vs Prospect)
  - Longest Sales monologue
- AI feedback (OpenAI or fallback JSON)
- Frontend: Upload form, metrics table, radar chart, AI feedback

---

## Setup

### Using Docker

```bash
docker-compose up --build
```

- Backend: `http://localhost:8000`
- Frontend: `http://localhost:5173`

### Environment

```env
OPENAI_API_KEY=your_api_key_here  # for AI feedback
DATABASE_URL=sqlite+aiosqlite:///./data/transcripts.db
APP_NAME=sales
ENV=development
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST   | `/api/transcripts` | Upload transcript |
| GET    | `/api/transcripts` | List transcripts |
| GET    | `/api/transcripts/:id/metrics` | Compute metrics |
| GET    | `/api/transcripts/:id/feedback` | Get AI feedback |

---
