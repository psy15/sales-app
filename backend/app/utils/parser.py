import re
from typing import List

WORD_RE = re.compile(r"\w+['-]?\w*|\w+")

SALES_LABELS = re.compile(r"^\s*(Sales|sales|Rep|rep|AE|Sales Rep|sales rep)\s*:\s*(.*)")
PROSPECT_LABELS = re.compile(r"^\s*(Prospect|prospect|Customer|customer|Lead|lead)\s*:\s*(.*)")

def count_words(text: str) -> int:
    return len(WORD_RE.findall(text))

def parse_transcript(text: str) -> List[dict]:
    if not text:
        return []

    lines = text.replace('\r\n', '\n').split('\n')
    turns = []
    current = None

    for raw in lines:
        line = raw.strip()
        if not line:
            continue

        m_sales = SALES_LABELS.match(line)
        m_pros = PROSPECT_LABELS.match(line)

        if m_sales:
            role = "sales"
            content = m_sales.group(2).strip()
            if current:
                turns.append(current)
            current = {"role": role, "text": content}
        elif m_pros:
            role = "prospect"
            content = m_pros.group(2).strip()
            if current:
                turns.append(current)
            current = {"role": role, "text": content}
        else:
            if current is None:
                current = {"role": "sales", "text": line}
            else:
                current["text"] = current["text"] + " " + line

    if current:
        turns.append(current)

    out = []
    for t in turns:
        text = t.get("text", "").strip()
        wc = count_words(text)
        if wc == 0:
            continue
        out.append({"role": t["role"], "text": text, "word_count": wc})

    return out
