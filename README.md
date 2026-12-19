# AI Agent

I built a Python command-line coding agent that uses OpenRouter to work on a small calculator app. It can list files, read and edit them, and run Python scripts. The project started with a single model request and ended with a test where the agent repaired a bug I had deliberately introduced.

## Build timeline

1. **December 14–15 · First model request.** I started with a Python entry point that printed a greeting, then connected it to OpenRouter and printed the model’s answer to a hard-coded question. I added a calculator app with unit tests so the agent would have a real codebase to work on. [`4f1703b`](https://github.com/hive-lord/ai-agent/commit/4f1703b), [`7aa853b`](https://github.com/hive-lord/ai-agent/commit/7aa853b), [`c6260ec`](https://github.com/hive-lord/ai-agent/commit/c6260ec)
2. **December 15–17 · Tools for working with code.** I added file listing, reading, writing, and Python execution. I then defined the tool schemas and connected model requests to the Python functions in `call_function.py`. The dispatcher passes `calculator/` as the tools’ working directory. [`0e439fb`](https://github.com/hive-lord/ai-agent/commit/0e439fb), [`4ee699d`](https://github.com/hive-lord/ai-agent/commit/4ee699d), [`73ca8d8`](https://github.com/hive-lord/ai-agent/commit/73ca8d8), [`e73d954`](https://github.com/hive-lord/ai-agent/commit/e73d954), [`bb4fa43`](https://github.com/hive-lord/ai-agent/commit/bb4fa43), [`1be77e6`](https://github.com/hive-lord/ai-agent/commit/1be77e6)
3. **December 18–19 · Refactor and complete the agent loop.** I split API setup, argument parsing, and the model request into smaller functions. On each turn, the loop adds the assistant’s message to the conversation, runs any requested tools, and adds their results before asking the model again. It prints the final `Response:` as soon as a reply requests no tools and exits with an error if it reaches 20 calls without an answer. [`e8e6432`](https://github.com/hive-lord/ai-agent/commit/e8e6432), [`2c6bfbc`](https://github.com/hive-lord/ai-agent/commit/2c6bfbc), [`dfabe55`](https://github.com/hive-lord/ai-agent/commit/dfabe55)
4. **December 19 · Test the agent on a real bug.** I raised `+` precedence from `1` to `3`, putting addition ahead of multiplication. That made `3 * 4 + 5` evaluate to `27` instead of `17`. The agent repaired the calculator by changing `+` back to `1` in `calculator/pkg/calculator.py`. I reviewed the diff and verified that all nine calculator tests passed before committing the fix. [`45be1af`](https://github.com/hive-lord/ai-agent/commit/45be1af), [`d5810c6`](https://github.com/hive-lord/ai-agent/commit/d5810c6)

## Run it locally

Install Python 3.13 or newer and `uv`. Run `uv sync` from the project root, then add your OpenRouter API key to a local `.env` file:

```dotenv
OPENROUTER_API_KEY=your_key_here
```

Ask the agent a question about the calculator:

```sh
uv run main.py "Explain how the calculator renders the result to the console."
```

Add `--verbose` to see tool results, conversation history, and token counts. The agent currently uses the `openrouter/free` model route.

Run the calculator tests with:

```sh
uv run python -m unittest discover -s calculator
```
