from openai import OpenAI
from src.config import OPENAI_API_KEY
import json

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
You extract interview questions and answers from transcripts.
Return only valid JSON. Do not add commentary.
"""

USER_PROMPT_TEMPLATE = """
Transcript:
{transcript}

Task:
Extract all interview questions asked by the interviewer and the corresponding answers from the candidate.

Rules:
- Ignore greetings and small talk
- Group follow-up clarifications into the same question
- Answers may span multiple turns
- Do not invent content

Return JSON in this format:
{{
  "questions": [
    {{
      "question": "...",
      "answer": "..."
    }}
  ]
}}
"""

def extract_qa(transcript_text: str) -> dict:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": USER_PROMPT_TEMPLATE.format(transcript=transcript_text)
            }
        ],
        temperature=0
    )

    return json.loads(response.choices[0].message.content)
