"""
Optional AI-powered explanation generator.
Falls back gracefully if OPENAI_API_KEY is not set.
"""

import os
import requests
import json

def ai_explain(org, user_causes, user_skills):
    """Return a short explanation string. If API key missing, return None."""
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        return None

    prompt = (
        f"The user cares about these causes: {', '.join(user_causes)}. "
        f"They can offer these skills: {', '.join(user_skills)}. "
        f"Suggest why they might volunteer at '{org['name']}', which focuses on {', '.join(org['causes'])} "
        f"and needs skills like {', '.join(org['skills_needed'])}. "
        f"Write one short, warm sentence (max 20 words) explaining the fit."
    )

    try:
        resp = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "gpt-4o-mini",
                "messages": [{"role": "user", "content": prompt}],
                "max_tokens": 40,
                "temperature": 0.7
            },
            timeout=8
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"].strip()
    except Exception:
        return None
