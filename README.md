# AI Agent

AI Agent is a Python command-line coding agent powered by OpenRouter. It can list, read, and edit files and run Python scripts in your workspace. I started with a single model request and built up to an agent that repaired a bug I deliberately introduced in its original demo project.

## Build timeline

`+--` **First model request**<br>
`|` I started with a Python script that printed a greeting, then got it to send a prompt to OpenRouter and print the answer. I added a calculator as the agent’s first project.<br>
`|` [`4f1703b`](https://github.com/hive-lord/ai-agent/commit/4f1703b) · [`7aa853b`](https://github.com/hive-lord/ai-agent/commit/7aa853b) · [`c6260ec`](https://github.com/hive-lord/ai-agent/commit/c6260ec)<br>
`|`<br>
`+--` **Tools for working with code**<br>
`|` I added file listing, reading, writing, and Python execution. Tool schemas let the model request those operations, and `call_function.py` runs them.<br>
`|` [`0e439fb`](https://github.com/hive-lord/ai-agent/commit/0e439fb) · [`4ee699d`](https://github.com/hive-lord/ai-agent/commit/4ee699d) · [`73ca8d8`](https://github.com/hive-lord/ai-agent/commit/73ca8d8) · [`e73d954`](https://github.com/hive-lord/ai-agent/commit/e73d954) · [`bb4fa43`](https://github.com/hive-lord/ai-agent/commit/bb4fa43) · [`1be77e6`](https://github.com/hive-lord/ai-agent/commit/1be77e6)<br>
`|`<br>
`+--` **A loop for multi-step tasks**<br>
`|` I refactored the CLI and built a loop that sends each tool result back to the model. It stops when the model gives a final answer, with a limit of 20 requests.<br>
`|` [`e8e6432`](https://github.com/hive-lord/ai-agent/commit/e8e6432) · [`2c6bfbc`](https://github.com/hive-lord/ai-agent/commit/2c6bfbc) · [`dfabe55`](https://github.com/hive-lord/ai-agent/commit/dfabe55)<br>
`|`<br>
`+--` **The agent fixes a bug**<br>
`|` I gave addition higher precedence than multiplication in the demo calculator. The agent restored the original precedence, so `3 * 4 + 5` went from `27` back to `17`. I reviewed its change and confirmed that all nine calculator tests passed.<br>
`|` [`45be1af`](https://github.com/hive-lord/ai-agent/commit/45be1af) · [`d5810c6`](https://github.com/hive-lord/ai-agent/commit/d5810c6)<br>
`|`<br>
`+--` **Standalone agent release**<br>
`|` The agent now runs against a project of your choice. The demo calculator and its tests are available in the linked commit history.

## Run it locally

Install Python 3.13 or newer and `uv`. Run `uv sync` from the project root, then add your OpenRouter API key to a local `.env` file:

```dotenv
OPENROUTER_API_KEY=your_key_here
```

From the directory you want the agent to work in, run the agent by pointing `uv` at its checkout:

```sh
uv run --project /path/to/ai-agent /path/to/ai-agent/main.py "List the Python files in this project."
```

The agent uses your current directory as its workspace. Add `--verbose` to see tool results, conversation history, and token counts. The default model route is `openrouter/free`.
