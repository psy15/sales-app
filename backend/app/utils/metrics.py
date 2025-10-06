from typing import List

def compute_metrics(turns: List[dict]) -> dict:
    sales_words = sum(t["word_count"] for t in turns if t["role"] == "sales")
    prospect_words = sum(t["word_count"] for t in turns if t["role"] == "prospect")
    total = sales_words + prospect_words
    sales_pct = round((sales_words / total * 100) if total else 0.0, 1)
    prospect_pct = round((prospect_words / total * 100) if total else 0.0, 1)
    longest_monologue_sales = max((t["word_count"] for t in turns if t["role"] == "sales"), default=0)
    num_turns_sales = sum(1 for t in turns if t["role"] == "sales")
    num_turns_prospect = sum(1 for t in turns if t["role"] == "prospect")
    sales_questions = sum(t["text"].count("?") for t in turns if t["role"] == "sales")
    question_rate_sales = round((sales_questions / num_turns_sales) if num_turns_sales else 0.0, 3)

    return {
        "sales_words": sales_words,
        "prospect_words": prospect_words,
        "sales_pct": sales_pct,
        "prospect_pct": prospect_pct,
        "longest_monologue_sales": longest_monologue_sales,
        "num_turns_sales": num_turns_sales,
        "num_turns_prospect": num_turns_prospect,
        "question_rate_sales": question_rate_sales,
    }
