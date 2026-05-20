from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL
import random

client = Groq(api_key=GROQ_API_KEY)

VARIATION_PHRASES = [
    "Lead with the candidate's most impressive achievement.",
    "Lead with the candidate's years of experience and domain fit.",
    "Lead with why this candidate stands out versus typical applicants.",
    "Lead with the specific skills that match the job description.",
]

def generate_submission(cv: str, jd: str, variation: int = 0) -> dict:
    variation_instruction = VARIATION_PHRASES[variation % len(VARIATION_PHRASES)]

    prompt = f"""You are an experienced recruitment consultant writing a candidate submission to a hiring manager.

Your job is to write two things:
1. A short candidate submission writeup (2-3 sentences max)
2. A structured email the hiring manager can scan in 30 seconds

Rules for the submission writeup:
- 2-3 sentences only — no paragraphs
- Sound like a human recruiter wrote it, not AI
- Be honest about fit — don't oversell a weak match
- Be specific — reference actual skills and achievements from the CV
- No buzzwords like "results-driven", "passionate", "proven track record"
- {variation_instruction}

Rules for the email draft:
The email must follow this exact structure:

Subject: [short subject line]

Hi [Hiring Manager],

[1-2 sentence intro — who you're submitting and for which role]

**Why [Candidate First Name]:**
• [Key achievement or skill point 1 — specific, numbers where possible]
• [Key achievement or skill point 2 — specific]
• [Key achievement or skill point 3 — specific]
• [Honest note on fit or one area to probe at interview]

**Our recommendation:**
[1 sentence — clear recommendation: strong fit / worth interviewing / proceed with caution + why]

Happy to arrange an introduction call at your convenience.

Best,
Rahul Kendale
AI Recruitment Specialist | kenrahu.com

Rules for bullet points:
- Each bullet must be specific — pull real data from the CV
- No generic statements
- If the candidate is a weak match, say so honestly in the recommendation

Return your response in exactly this format:
SUBMISSION_WRITEUP:
[writeup here]

EMAIL_DRAFT:
[full email here]

---

CANDIDATE CV:
{cv}

JOB DESCRIPTION:
{jd}
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
    )

    raw = response.choices[0].message.content

    writeup = ""
    email = ""

    if "SUBMISSION_WRITEUP:" in raw and "EMAIL_DRAFT:" in raw:
        parts = raw.split("EMAIL_DRAFT:")
        writeup_part = parts[0].replace("SUBMISSION_WRITEUP:", "").strip()
        email_part = parts[1].strip()
        writeup = writeup_part
        email = email_part
    else:
        writeup = raw
        email = ""

    return {"writeup": writeup, "email": email}
