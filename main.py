import json
import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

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
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

responce = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    tools=available_functions,
)

#printing the responce
if responce.usage is not None:
    prompt_tokens = responce.usage.prompt_tokens
    completion_tokens = responce.usage.completion_tokens
else:
    raise RuntimeError("Usage information not available in the response.")

output = responce.choices[0].message
def print_verbose():
    print(f"User prompt: {messages}")
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {completion_tokens}")


def print_response():
    if output.tool_calls:
        for tool_call in output.tool_calls:
            function_args = json.loads(tool_call.function.arguments or "{}")
            result_message = call_function(function_args)
            if args.verbose:
                print(f"-> {result_message['content']}")

    print(f"Response: {output.content}")

if args.verbose:
    print_verbose()
print_response()


