# NammaPath AI 🧭

**A source-aware public-opportunity discovery prototype.**

NammaPath AI demonstrates how a user could search a curated knowledge base of scholarships, skill-development programmes, and public-benefit opportunities using natural-language questions. It includes transparent retrieval results and a preliminary rule-based eligibility screen.

> ⚠️ **Important:** The bundled records in `data/schemes.json` are fictional demo records. They are NOT real government schemes. The links point to the Government of India portal only as a general reference, not as confirmation of the fictional records. Do not use the demo data to make real application decisions.

## Features

- Natural-language search over a structured knowledge base.
- TF-IDF keyword and phrase retrieval.
- Transparent match scores and record-level source fields.
- Preliminary eligibility screening based on explicit demo rules.
- Streamlit user interface.
- Easy-to-edit JSON data file.

## Project architecture

```text
User question
     |
     v
Streamlit interface (app.py)
     |
     v
TF-IDF retrieval (src/retrieval.py)
     |
     v
Curated JSON knowledge base (data/schemes.json)
     |
     +----> Source-aware response (src/assistant.py)
     |
     +----> Preliminary rule check (src/eligibility.py)
```

## Run locally

### 1. Install Python

Use Python 3.10 or newer.

### 2. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/NammaPath-AI.git
cd NammaPath-AI
```

### 3. Create a virtual environment (recommended)

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the app

```bash
streamlit run app.py
```

Streamlit will show a local URL, usually `http://localhost:8501`.

## Add verified scheme records

Edit `data/schemes.json`. Each record should follow this structure:

```json
{
  "id": "unique-record-id",
  "name": "Official scheme name",
  "category": "Education",
  "summary": "Short factual description based on an official source.",
  "target_group": "Who the official source says the scheme is for.",
  "keywords": ["student", "scholarship"],
  "documents": ["Only documents listed by the official source"],
  "source_name": "Name of official government department or portal",
  "source_url": "https://official-government-domain.example/page",
  "status": "Verified — confirm current application window",
  "last_reviewed": "YYYY-MM-DD",
  "eligibility_rules": {
    "min_age": 18,
    "max_age": 30,
    "education_levels": ["undergraduate"],
    "max_annual_income": 250000,
    "states": ["Tamil Nadu"]
  }
}
```

Only enter eligibility conditions that are explicitly supported by the linked official source. If a condition is missing or unclear, do not invent it. Record the review date and re-check details before publishing.

## Current limitations

- TF-IDF is a lightweight baseline, not a large language model.
- Tamil and other Indian-language semantic search is not implemented yet. The current search works best with English keywords.
- Eligibility rules are only as accurate as the curated data.
- No user accounts or personal-document uploads are included.
- No live government API is connected.
- Search matches do not establish eligibility or guarantee benefits.

## Responsible-use and privacy notes

- Do not collect Aadhaar numbers, bank details, passwords, or unnecessary personal data.
- Never ask users to upload sensitive identity documents to this prototype.
- Link directly to official sources and show the date each record was reviewed.
- Clearly label expired, uncertain, or unverified information.
- A government department or portal alone makes the final eligibility decision.

## Suggested future improvements

1. Add verified scheme records from official central and Tamil Nadu portals.
2. Add multilingual embeddings for Tamil-English semantic retrieval.
3. Add a retrieval-augmented generation (RAG) layer that answers only from retrieved official text and cites each source.
4. Add automated link checks and record-expiry reminders.
5. Add accessibility and voice input after testing language accuracy.

## License

MIT — see `LICENSE`.
