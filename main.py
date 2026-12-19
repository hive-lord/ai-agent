import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI

from call_function import available_functions, call_function
from prompts import system_prompt

load_dotenv()


def setup_api() -> OpenAI:
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("api key not found")

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    return parser.parse_args()


def ai_response(client: OpenAI, messages):
    return client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )


def count_tokens(response):
    if response.usage is not None:
        prompt_tokens = response.usage.prompt_tokens
        output_tokens = response.usage.completion_tokens
    else:
        raise RuntimeError("Usage information not available in the response.")
    return prompt_tokens, output_tokens


def print_verbose(messages, prompt_tokens, output_tokens):
    print(f"User prompt: {messages}")
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {output_tokens}")


def main() -> None:
    args = parse_args()
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    client = setup_api()
    for _ in range(20):
        response = ai_response(client, messages)
        message = response.choices[0].message
        output = response.choices[0].message
        messages.append(message)
        if output.tool_calls:
            for tool_call in output.tool_calls:
                result_message = call_function(tool_call, verbose=args.verbose)
                if not result_message["content"]:
                    raise Exception("No output from tool call")
                if args.verbose:
                    print(f"-> {result_message['content']}")
                messages.append(result_message)
        else:
            prompt_tokens, output_tokens = count_tokens(response)
            if args.verbose:
                print_verbose(messages, prompt_tokens, output_tokens)
            print(f"Response: {output.content}")
            return

    raise SystemExit("No final response after 20 iterations.")


if __name__ == "__main__":
    main()
