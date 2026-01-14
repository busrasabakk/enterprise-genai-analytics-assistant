"""
Enterprise Semantic AI Analytics Assistant
Author: Busra Sabak

This module demonstrates a simplified semantic AI assistant
for analytics-related question answering.
"""

from typing import List
import math


# ---------------------------
# Mock Analytics Dataset
# ---------------------------
analytics_data = [
    {"metric": "Total Sales", "value": 1250000, "period": "Q1"},
    {"metric": "Total Sales", "value": 1480000, "period": "Q2"},
    {"metric": "Customer Count", "value": 3200, "period": "Q1"},
    {"metric": "Customer Count", "value": 3700, "period": "Q2"},
]


# ---------------------------
# Simple Semantic Matching
# ---------------------------
def semantic_score(query: str, text: str) -> float:
    """
    Very lightweight semantic similarity scoring.
    (Keyword-based on purpose for transparency.)
    """
    query_tokens = set(query.lower().split())
    text_tokens = set(text.lower().split())
    intersection = query_tokens.intersection(text_tokens)

    if not query_tokens:
        return 0.0

    return len(intersection) / len(query_tokens)


def retrieve_relevant_metrics(query: str, data: List[dict]) -> List[dict]:
    scored_items = []

    for item in data:
        text_representation = f"{item['metric']} {item['period']}"
        score = semantic_score(query, text_representation)

        if score > 0:
            scored_items.append((score, item))

    scored_items.sort(reverse=True, key=lambda x: x[0])
    return [item for _, item in scored_items]


# ---------------------------
# Analytics Reasoning
# ---------------------------
def analyze_metrics(metrics: List[dict]) -> str:
    if not metrics:
        return "No relevant analytics data found for the given question."

    response_lines = []
    for m in metrics:
        response_lines.append(
            f"{m['metric']} in {m['period']} is {m['value']:,}"
        )

    return "\n".join(response_lines)


# ---------------------------
# Assistant Entry Point
# ---------------------------
def ask_analytics_assistant(question: str) -> str:
    relevant_metrics = retrieve_relevant_metrics(question, analytics_data)
    return analyze_metrics(relevant_metrics)


if __name__ == "__main__":
    print("Enterprise Semantic AI Analytics Assistant")
    print("-----------------------------------------")

    user_question = input("Ask a business question: ")
    answer = ask_analytics_assistant(user_question)

    print("\nAnswer:")
    print(a
