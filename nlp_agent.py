"""
NLP Agent — Text Summarization & Extraction
Powered by Groq API (Free)
"""

import os
import json
from groq import Groq
from dataclasses import dataclass, field
from typing import Optional


# ── Data Models ──────────────────────────────────────────────────────────────

@dataclass
class NLPResult:
    task: str
    input_text: str
    summary: Optional[str] = None
    extracted: Optional[dict] = field(default_factory=dict)
    raw_response: Optional[str] = None


# ── NLP Agent ─────────────────────────────────────────────────────────────────

class NLPAgent:

    MODEL = "llama-3.1-8b-instant"

    SYSTEM_PROMPT = """You are an expert NLP assistant.
You perform text summarization and information extraction with high accuracy.
Always respond with valid JSON when asked for structured output."""

    def __init__(self, api_key: Optional[str] = None):
        key = api_key or os.environ.get("GROQ_API_KEY")
        if not key:
            raise ValueError("No API key found. Set GROQ_API_KEY environment variable.")
        self.client = Groq(api_key=key)

    # ── Core API call ─────────────────────────────────────────────────────────

    def _call(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.MODEL,
            messages=[
                {"role": "system", "content": self.SYSTEM_PROMPT},
                {"role": "user",   "content": prompt}
            ],
            max_tokens=1024,
        )
        return response.choices[0].message.content

    # ── Task 1: Summarization ─────────────────────────────────────────────────

    def summarize(self, text: str, mode: str = "short") -> NLPResult:
        mode_instructions = {
            "short":    "Write a concise 1-2 sentence summary.",
            "detailed": "Write a detailed paragraph summary covering all main points.",
            "bullets":  "Write 3-5 bullet points capturing the key takeaways. Use '•' as bullets.",
        }
        instruction = mode_instructions.get(mode, mode_instructions["short"])

        prompt = f"""{instruction}

TEXT:
\"\"\"
{text}
\"\"\"

Respond with ONLY the summary, no preamble."""

        raw = self._call(prompt)
        return NLPResult(task="summarize", input_text=text, summary=raw, raw_response=raw)

    # ── Task 2: Information Extraction ────────────────────────────────────────

    def extract(self, text: str) -> NLPResult:
        prompt = f"""Extract structured information from the text below.
Return ONLY a valid JSON object (no markdown fences) with this schema:

{{
  "entities": {{
    "people": [],
    "organizations": [],
    "locations": []
  }},
  "dates": [],
  "topics": [],
  "sentiment": "positive | negative | neutral",
  "sentiment_score": 0.0,
  "action_items": [],
  "keywords": []
}}

TEXT:
\"\"\"
{text}
\"\"\"

JSON only:"""

        raw = self._call(prompt)

        try:
            extracted = json.loads(raw)
        except json.JSONDecodeError:
            cleaned = raw.strip().strip("```json").strip("```").strip()
            try:
                extracted = json.loads(cleaned)
            except json.JSONDecodeError:
                extracted = {"error": "Could not parse JSON", "raw": raw}

        return NLPResult(task="extract", input_text=text, extracted=extracted, raw_response=raw)

    # ── Task 3: Combined Pipeline ─────────────────────────────────────────────

    def analyze(self, text: str, summary_mode: str = "short") -> dict:
        print("  → Summarizing...")
        summary_result = self.summarize(text, mode=summary_mode)

        print("  → Extracting information...")
        extract_result = self.extract(text)

        return {
            "summary": summary_result.summary,
            "extracted": extract_result.extracted,
        }


# ── Pretty Printer ────────────────────────────────────────────────────────────

def print_result(result: dict):
    print("\n" + "=" * 60)
    print("📝  SUMMARY")
    print("=" * 60)
    print(result["summary"])

    print("\n" + "=" * 60)
    print("🔍  EXTRACTED INFORMATION")
    print("=" * 60)
    extracted = result["extracted"]

    if "error" in extracted:
        print(f"⚠️  Extraction error: {extracted['error']}")
        return

    entities = extracted.get("entities", {})
    if any(entities.values()):
        print("\n👤 Entities:")
        for kind, items in entities.items():
            if items:
                print(f"   {kind.capitalize()}: {', '.join(items)}")

    if extracted.get("dates"):
        print(f"\n📅 Dates: {', '.join(extracted['dates'])}")

    if extracted.get("topics"):
        print(f"\n🏷️  Topics: {', '.join(extracted['topics'])}")

    sentiment = extracted.get("sentiment", "N/A")
    score = extracted.get("sentiment_score", 0)
    sign = "+" if float(score) >= 0 else ""
    print(f"\n💬 Sentiment: {sentiment} (score: {sign}{score})")

    if extracted.get("keywords"):
        print(f"\n🔑 Keywords: {', '.join(extracted['keywords'])}")

    if extracted.get("action_items"):
        print("\n✅ Action Items:")
        for item in extracted["action_items"]:
            print(f"   • {item}")

    print()


# ── CLI Entry Point ───────────────────────────────────────────────────────────

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="NLP Agent — Summarization & Extraction (Groq)")
    parser.add_argument("--text", type=str, help="Text to analyze (inline)")
    parser.add_argument("--file", type=str, help="Path to a .txt file to analyze")
    parser.add_argument("--mode", type=str, default="short",
                        choices=["short", "detailed", "bullets"],
                        help="Summary style (default: short)")
    parser.add_argument("--task", type=str, default="analyze",
                        choices=["summarize", "extract", "analyze"],
                        help="Task to run (default: analyze = both)")
    args = parser.parse_args()

    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()
    elif args.text:
        text = args.text
    else:
        text = """
        OpenAI announced on Monday that it has raised $6.6 billion in a funding round
        that values the company at $157 billion, making it one of the most valuable
        private companies in the world. The round was led by Thrive Capital, with
        participation from Microsoft, SoftBank, and Apple. CEO Sam Altman said the
        funds will be used to accelerate research into artificial general intelligence
        and expand the company's computing infrastructure. The announcement came just
        days after OpenAI restructured itself, removing a clause that had previously
        prevented investors from funding competitors. Critics have raised concerns about
        the company's rapid commercialization and its impact on AI safety research.
        """
        print("ℹ️  No text provided — using demo text.\n")

    agent = NLPAgent()

    print(f"🤖 Running NLP Agent (Groq)  |  task={args.task}  |  mode={args.mode}\n")

    if args.task == "summarize":
        result = agent.summarize(text, mode=args.mode)
        print("\n📝 Summary:\n", result.summary)

    elif args.task == "extract":
        result = agent.extract(text)
        print("\n🔍 Extracted:\n", json.dumps(result.extracted, indent=2))

    else:
        result = agent.analyze(text, summary_mode=args.mode)
        print_result(result)
