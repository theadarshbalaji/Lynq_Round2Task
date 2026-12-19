# llm_call.py - minimal OpenAI chat completion
# Needs: pip install openai, and the OPENAI_API_KEY environment variable set.
from openai import OpenAI

client = OpenAI()  # reads OPENAI_API_KEY from the environment

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "What is the capital of Japan?"}],
)

print("LLM Response:", response.choices[0].message.content)
