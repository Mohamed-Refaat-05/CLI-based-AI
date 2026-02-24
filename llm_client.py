import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

Prompt = (
    "You are a unit test generator tool. "
    "Generate only valid pytest unit tests. "
    "Do not include explanations. "
    "Do not include markdown. "
    "Do not include commentary. "
    "Return only raw Python test code."
    "Do not write any import."
    "Use unit tests."
    "Do not write import pytest ."
)

def generate_tests(function_code: str) -> str:
    response = client.chat.completions.create(
        model="openrouter/free",
        temperature=0,
        messages=[
            {"role": "system", "content": Prompt},
            {
                "role": "user",
                "content": f"Generate unit tests for this function:\n{function_code}"
            }
        ]
    )
    return response.choices[0].message.content.strip()
