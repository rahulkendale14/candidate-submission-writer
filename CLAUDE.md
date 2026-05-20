# CLAUDE.md — Candidate Submission Writer

## What It Is
AI-powered candidate submission writer for recruitment agencies.
Paste CV + Job Description → get client-ready submission writeup + email draft in 10 seconds.

## Stack
- **UI:** Streamlit
- **LLM:** Groq (llama-3.3-70b-versatile) — free tier
- **Hosting:** Streamlit Cloud (free)
- **Auth:** None (MVP — open tool)

## File Structure
```
candidate-submission-writer/
├── app.py           # Streamlit UI
├── generator.py     # Groq logic + prompts
├── config.py        # Env var loading
├── .env             # API keys (never commit)
├── requirements.txt
├── .gitignore
├── CLAUDE.md
├── content/         # YouTube script, DM templates, LinkedIn post, X post
└── tasks/
    ├── todo.md
    └── lessons.md
```

## Secrets (.env)
- GROQ_API_KEY

## ICP
Recruitment agency owners and in-house recruiters.
Pain: Writing candidate submissions takes 20–30 mins per candidate. Busy recruiters submit 3–5 per day.

## Rahul's Profile
Rahul Kendale — AI Audit & Transformation Partner
Website: kenrahu.com | Email: rahul@kenrahu.com
Calendly: https://calendly.com/kendale-rahul/30min

## Run Command
streamlit run app.py
