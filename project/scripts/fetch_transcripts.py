"""Download the transcripts of the course videos into knowledge/transcripts/ (one Markdown file per video).

The transcripts belong to their creators (IBM Technology, Andrej Karpathy), so they are NOT committed to this
public repository (see .gitignore). Run this script once to rebuild the knowledge base locally:

    pip install youtube-transcript-api
    python3 scripts/fetch_transcripts.py
"""

import re
import sys
import time
from pathlib import Path

from youtube_transcript_api import YouTubeTranscriptApi

OUT = Path(__file__).resolve().parent.parent / "knowledge" / "transcripts"

VIDEOS = [  # (video id, concept, title) - the list in the course assignment
    ("7xTGNNLPyMI", "LLMs in depth (Karpathy)", "Deep Dive into LLMs like ChatGPT"),
    ("5sLYAQS9sWQ", "How LLMs work", "How Large Language Models Work"),
    ("qYNweeDHiyU", "AI, machine learning and generative AI", "AI, Machine Learning, Deep Learning and Generative AI Explained"),
    ("ZXiruGOCn9s", "Transformers", "What are Transformers?"),
    ("-QVoIxEpFkM", "Context windows", "What is a Context Window? Unlocking LLM Secrets"),
    ("cfqtFvWOfg0", "Hallucinations", "Why Large Language Models Hallucinate"),
    ("i1ZmNUbRGD4", "Probabilistic versus deterministic outcomes", "AI Agents vs Business Rules: Which Should Make Decisions?"),
    ("wgfSDrqYMJ4", "Embeddings", "What are Word Embeddings?"),
    ("t9IDoenf-lo", "Vector databases", "What is a Vector Database?"),
    ("T-D1OfcDW1M", "Retrieval-augmented generation (RAG)", "What is Retrieval-Augmented Generation?"),
    ("vD0E3EUb8-8", "Prompt versus context engineering", "Context Engineering vs. Prompt Engineering"),
    ("h8gMhXYAv1k", "Tool calling", "What is Tool Calling? Connecting LLMs to Your Data"),
    ("7j1t3UZA1TY", "MCP and APIs", "MCP vs API: Simplifying AI Agent Integration with External Data"),
    ("F8NKVhkZZWI", "AI agents", "What are AI Agents?"),
    ("4Vg2aVtrX8k", "Business workflows", "Building AI Agents for Real-World Problems & Workflows"),
    ("Lg-meK5IU8Q", "Agent skills", "What AI Agent Skills Are and How They Work"),
    ("BacJ6sEhqMo", "Memory", "The Four Types of Memory Every AI Agent Needs"),
    ("enLbj0igyx4", "Reasoning models", "What Are Large Reasoning Models?"),
    ("RRKwmeyIc24", "Complete AI systems", "What Is an AI Stack?"),
    ("jrHRe9lSqqA", "Prompt injection", "What Is a Prompt Injection Attack?"),
    ("kDY4TodQwbg", "Benchmarks", "What are Large Language Model Benchmarks?"),
    ("trfUBIDeI1Y", "Evaluating AI outputs", "LLM as a Judge: Scaling AI Evaluation Strategies"),
    ("jFHPEQi55Ko", "Explainability", "What is Explainable AI?"),
    ("HIusawrGBN4", "Synthetic data", "What is Synthetic Data?"),
    ("C1ecR-sIE1A", "Selecting business applications", "Select the right AI use case for your business"),
]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    api = YouTubeTranscriptApi()
    failed = []
    for i, (vid, concept, title) in enumerate(VIDEOS, 1):
        path = OUT / f"{i:02d}-{slug(concept)}.md"
        if path.exists():
            print(f"  have {path.name}")
            continue
        try:
            tr = api.fetch(vid, languages=["en", "en-US", "en-GB"])
            text = " ".join(s.text.replace("\n", " ") for s in tr)
            text = re.sub(r"\s+", " ", text).strip()
            path.write_text(f"# {concept}: {title}\n\nSource: https://www.youtube.com/watch?v={vid}\n\n{text}\n",
                            encoding="utf-8")
            print(f"  ok   {path.name} ({len(text.split())} words)")
        except Exception as e:  # noqa: BLE001
            failed.append(vid)
            print(f"  FAIL {vid} {concept}: {type(e).__name__}: {str(e)[:150]}")
        time.sleep(2)
    print(f"done; failed: {failed}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
