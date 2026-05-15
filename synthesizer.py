from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def generate_answer(query, results):

    try:
        context = "\n".join(
            [r.get("text", str(r)) for r in results]
        )
    except:
        context = str(results)

    prompt = f"""
Answer using only this context.

Context:
{context}

Question:
{query}
"""

    response = client.chat.completions.create(
        model="meta-llama/llama-3-8b-instruct",

        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content