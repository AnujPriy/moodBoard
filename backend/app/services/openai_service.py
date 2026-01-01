import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_routine(user_input: str):
    prompt = f"""
You are a wellness assistant.
Create a simple, safe, structured routine.

User input:
{user_input}

Return:
- Morning routine
- Night routine
- Notes
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
