import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse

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

# setting up argparser
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`


#sample responce
messages = [
    {
        "role": "user",
        "content": args.user_prompt,
    }
]

responce = client.chat.completions.create(
    model="openrouter/free",
    messages=messages
)

#printing the responce
if responce.usage is not None:
    prompt_tokens = responce.usage.prompt_tokens
    completion_tokens = responce.usage.completion_tokens
else:
    raise RuntimeError("Usage information not available in the response.")

output = responce.choices[0].message.content
def print_verbose():
    if args.verbose:
        print(f"User prompt: {messages}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {completion_tokens}")
    print(f"Response: {output}")

print_verbose()


