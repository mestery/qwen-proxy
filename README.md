# Qwen Proxy for llama-server

This proxy acts as an intermediary between a llama-server instance running Qwen3-Coder models and the Qwen CLI.

## Setup

It's recommended to use a virtual environment to manage dependencies. First, create and activate a virtual environment:

```bash
python -m venv qwen_proxy_env
source qwen_proxy_env/bin/activate  # On Windows: qwen_proxy_env\Scripts\activate
```

Then install the required dependencies:

```bash
pip install flask requests
```

## Running the Proxy

Start the proxy server:
```bash
python qwen_proxy.py
```

The proxy will run on `http://127.0.0.1:8081`.

## Configuration

The proxy is configured to connect to a llama-server instance running at `http://127.0.0.1:8012/v1` by default. You can modify this in the `LLAMA_SERVER` variable in `qwen_proxy.py` if needed.

## Running llama-server

To run a llama-server instance with Qwen3-Coder models, use the following command:

```bash
llama-server -hf unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF:Q4_K_XL \
    --jinja -ngl 99 --threads -1 --ctx-size 32768 --batch-size 128 \
    --temp 0.7 --min-p 0.0 --top-p 0.80 --top-k 20 --repeat-penalty 1.05 --port 8012
```

### Parameter explanations:

- `-hf unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF:Q4_K_XL` - Specifies the model to use (Qwen3-Coder 30B with Q4_K_XL quantization)
- `--jinja` - Enables Jinja template support
- `-ngl 99` - Uses 99 GPU layers for inference
- `--threads -1` - Uses all available CPU threads
- `--ctx-size 32768` - Sets context window size to 32,768 tokens
- `--batch-size 128` - Processes batches of 128 tokens at a time
- `--temp 0.7` - Sets sampling temperature (higher = more creative, lower = more focused)
- `--min-p 0.0` - Minimum probability for nucleus sampling
- `--top-p 0.80` - Nucleus sampling parameter (probability mass to consider)
- `--top-k 20` - Top-K sampling parameter (consider only top 20 tokens)
- `--repeat-penalty 1.05` - Penalty for repeated tokens
- `--port 8012` - Sets the server port to 8012

## Usage with Qwen CLI

To use this proxy with the Qwen CLI, set the following environment variables:

```bash
export QWEN_API_BASE=http://127.0.0.1:8081/v1
export QWEN_API_KEY=any_value
```

Then you can use the Qwen CLI as normal:

```bash
qwen chat
```

## How It Works

The proxy forwards requests from the Qwen CLI to the llama-server instance, adding a `n_keep` option to keep 1024 tokens in context. It preserves streaming responses for a better user experience.

## References

- [Qwen3 Coder](https://github.com/QwenLM/Qwen3-Coder)
- [Qwen Code](https://github.com/QwenLM/qwen-code)
- [llama.cpp](https://github.com/ggerganov/llama.cpp)
- [llama-server](https://github.com/ggerganov/llama.cpp/tree/master/examples/server)
- [Qwen3 Coder Overview](https://ollama.com/library/qwen3-coder)
- [Running qwen3-coder locally](https://docs.unsloth.ai/basics/qwen3-coder-how-to-run-locally)
