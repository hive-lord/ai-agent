# AI Agent

AI Agent is a Python command-line coding agent powered by OpenRouter. It can list, read, and edit files and run Python scripts in your workspace. I started with a single model request and built up to an agent that repaired a bug I deliberately introduced in its original demo project.

## Build timeline

```text
o  First model request
|  A hello-world script sends its first OpenRouter prompt.
|
o  File and Python tools
|  The model can list, read, write, and run project files.
|
o  Agent loop
|  Tool results go back to the model, up to 20 requests.
|
o  First bug fix
|  The agent restores calculator operator precedence.
|
o  Standalone release
   The agent runs in the project directory you choose.
```

### Commits behind the milestones

- **First request and demo project.** [Initial script](https://github.com/hive-lord/ai-agent/commit/4f1703b), [OpenRouter request](https://github.com/hive-lord/ai-agent/commit/7aa853b), [calculator demo](https://github.com/hive-lord/ai-agent/commit/c6260ec)
- **Tools.** [List files](https://github.com/hive-lord/ai-agent/commit/0e439fb), [read files](https://github.com/hive-lord/ai-agent/commit/4ee699d), [write files](https://github.com/hive-lord/ai-agent/commit/73ca8d8), [run Python](https://github.com/hive-lord/ai-agent/commit/e73d954), [tool schemas](https://github.com/hive-lord/ai-agent/commit/bb4fa43), [dispatcher](https://github.com/hive-lord/ai-agent/commit/1be77e6)
- **Agent loop.** [Rewrite started](https://github.com/hive-lord/ai-agent/commit/e8e6432), [CLI refactor](https://github.com/hive-lord/ai-agent/commit/2c6bfbc), [tool-call loop](https://github.com/hive-lord/ai-agent/commit/dfabe55)
- **Calculator bug.** I put addition ahead of multiplication, so `3 * 4 + 5` returned `27`. The agent restored the original precedence and all nine tests passed. [Introduced bug](https://github.com/hive-lord/ai-agent/commit/45be1af), [agent’s fix](https://github.com/hive-lord/ai-agent/commit/d5810c6)
- **Standalone agent.** [Release source](https://github.com/hive-lord/ai-agent/commit/18d1289), [v0.1.0](https://github.com/hive-lord/ai-agent/releases/tag/v0.1.0)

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
