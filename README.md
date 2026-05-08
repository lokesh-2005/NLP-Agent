# 🤖 NLP Agent — Text Summarization & Extraction
Powered by **Groq API** (Free) using **LLaMA 3.1**

---

## What It Does
- 📝 **Summarizes** any text in 3 styles — short, detailed, or bullet points
- 🔍 **Extracts** structured information — entities, dates, topics, sentiment, keywords, action items
- ⚡ **Fast & Free** — runs on Groq's free tier, works in India and worldwide

---

## Setup (Do This Once)

### Step 1 — Make sure Python is installed
```bash
python --version
```
If not installed, download from [python.org](https://python.org)

---

### Step 2 — Create your project folder
```
NLP Agent/
├── nlp_agent.py
└── requirements.txt
```

---

### Step 3 — Open folder in VSCode
**File → Open Folder → select NLP Agent**

Then open terminal: **Ctrl + `**

---

### Step 4 — Create virtual environment
```bash
python -m venv venv
```

Activate it:
```bash
venv\Scripts\activate
```
You should see **(venv)** appear in terminal ✅

> ⚠️ If you get a scripts disabled error, run this first:
> ```bash
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```

---

### Step 5 — Install dependencies
```bash
pip install -r requirements.txt
```

---

### Step 6 — Get your free Groq API key
1. Go to [console.groq.com](https://console.groq.com)
2. Sign up with Google account
3. Click **API Keys** → **Create API Key**
4. Copy the key (starts with `gsk_...`)

---

### Step 7 — Set your API key
```bash
$env:GROQ_API_KEY="gsk_your-key-here"
```
> ⚠️ This must be run every time you open a new terminal. To make it permanent, add `GROQ_API_KEY` to your Windows Environment Variables.

---

## Running the Agent

### ▶ Basic run (uses built-in demo text)
```bash
python nlp_agent.py
```

---

### 📄 Analyze your own text directly
```bash
python nlp_agent.py --text "Elon Musk announced that Tesla will launch a new electric truck in India by December 2025, partnering with Tata Motors for local manufacturing."
```

---

### 📁 Analyze a text file
```bash
python nlp_agent.py --file article.txt
```
> Just put your `.txt` file inside the `NLP Agent` folder and use its filename.

---

## Summary Modes

### 🔹 Short summary (default) — 1-2 sentences
```bash
python nlp_agent.py --text "your text here" --mode short
```

### 🔹 Detailed summary — full paragraph
```bash
python nlp_agent.py --text "your text here" --mode detailed
```

### 🔹 Bullet points — 3-5 key takeaways
```bash
python nlp_agent.py --text "your text here" --mode bullets
```

---

## Task Options

### 🔹 Full analysis — summary + extraction (default)
```bash
python nlp_agent.py --text "your text here" --task analyze
```

### 🔹 Summarize only
```bash
python nlp_agent.py --text "your text here" --task summarize
```

### 🔹 Extract info only
```bash
python nlp_agent.py --text "your text here" --task extract
```

---

## Combining Options

### Bullet points from a file
```bash
python nlp_agent.py --file article.txt --mode bullets
```

### Detailed summary only from inline text
```bash
python nlp_agent.py --text "your text here" --task summarize --mode detailed
```

### Extract info from a file
```bash
python nlp_agent.py --file report.txt --task extract
```

---

## Example Output

```
🤖 Running NLP Agent (Groq)  |  task=analyze  |  mode=bullets

  → Summarizing...
  → Extracting information...

============================================================
📝  SUMMARY
============================================================
• OpenAI raised $6.6 billion at a $157 billion valuation
• Round led by Thrive Capital with Microsoft, SoftBank, Apple
• Funds will go toward AGI research and computing infrastructure
• Critics raised concerns about AI safety and commercialization

============================================================
🔍  EXTRACTED INFORMATION
============================================================

👤 Entities:
   People: Sam Altman
   Organizations: OpenAI, Thrive Capital, Microsoft, SoftBank, Apple

📅 Dates: Monday

🏷️  Topics: funding, AGI, investment, AI safety

💬 Sentiment: neutral (score: +0.0)

🔑 Keywords: funding, AGI, valuation, restructuring, infrastructure
```

---

## Using as a Python Module

```python
from nlp_agent import NLPAgent

agent = NLPAgent()  # reads GROQ_API_KEY from environment

text = "Your article or document text here..."

# Short summary
result = agent.summarize(text, mode="short")
print(result.summary)

# Detailed summary
result = agent.summarize(text, mode="detailed")
print(result.summary)

# Bullet points
result = agent.summarize(text, mode="bullets")
print(result.summary)

# Extract structured info
result = agent.extract(text)
print(result.extracted)

# Full pipeline (summary + extraction)
output = agent.analyze(text, summary_mode="bullets")
print(output["summary"])
print(output["extracted"])
```

---

## Extracted Info Schema

```json
{
  "entities": {
    "people": ["Sam Altman"],
    "organizations": ["OpenAI", "Microsoft"],
    "locations": ["San Francisco"]
  },
  "dates": ["Monday", "2025"],
  "topics": ["funding", "AI research"],
  "sentiment": "neutral",
  "sentiment_score": 0.0,
  "action_items": ["Expand computing infrastructure"],
  "keywords": ["funding", "AGI", "valuation"]
}
```

---

## Troubleshooting

| Error | Fix |
|---|---|
| `ModuleNotFoundError: groq` | Run `pip install -r requirements.txt` |
| `AuthenticationError` | Re-check your API key and re-run `$env:GROQ_API_KEY="..."` |
| `model_decommissioned` | Change MODEL in `nlp_agent.py` to `llama-3.1-8b-instant` |
| `venv not activating` | Run `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` first |
| `python not found` | Use `python3` instead of `python` |
| API key resets on restart | Add `GROQ_API_KEY` to Windows Environment Variables permanently |

---

## Project Structure

```
NLP Agent/
├── nlp_agent.py       ← main agent code
├── requirements.txt   ← dependencies (just groq)
└── README.md          ← this file
```

---

## Free Tier Limits (Groq)

| Model | Requests/min | Requests/day | Tokens/min |
|---|---|---|---|
| llama-3.1-8b-instant | 30 | 14,400 | 131,072 |

More than enough for personal use and learning projects.
