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
user_input = "Hello, how are you?"
responce = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": user_input,
        }
    ],
)

#printing the responce
if responce.usage is not None:
    prompt_tokens = responce.usage.prompt_tokens
    completion_tokens = responce.usage.completion_tokens
else:
    raise RuntimeError("Usage information not available in the response.")

output = responce.choices[0].message.content

print(f"User Prompt: {user_input}")
print(f"Prompt tokens: {prompt_tokens}")
print(f"Response tokens: {completion_tokens}")
print(f"Response: {output}")

