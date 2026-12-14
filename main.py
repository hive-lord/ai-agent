import os
from dotenv import load_dotenv

from openai import OpenAI

#loading api key from env
load_dotenv()

#raising execption if api not there
api_key = os.environ.get("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("api key not found")

#setting up base url
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

#sample responce
responce = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
        }
    ],
)

print(responce.choices[0].message.content)