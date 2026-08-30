# claude-mcp

Minimal instructions to run the MCP program in this folder.

Prerequisites
- Python 3.10+ (or compatible)
- A virtual environment in `venv` (recommended)

Quick start

1. Create and activate a virtualenv (if you don't have one):

```bash
python -m venv venv
source venv/bin/activate
```

2. Install runtime dependencies:

```bash
pip install --upgrade pip
pip install mcp httpx
```

3. Run the MCP program:

```bash
cd claude-mcp
source venv/bin/activate
# unbuffered output helps seeing logs immediately
PYTHONUNBUFFERED=1 python external_api_mcp.py
```

What to expect
- The script should start and print runtime logs and the listening address (e.g. localhost:8000).

Quick tests

- Call the tool directly (no server required):

```bash
source venv/bin/activate
python -c "from external_api_mcp import get_simple_weather; print(get_simple_weather('London'))"
```

- If the server prints an HTTP endpoint, you can use `curl` or `httpx` to call it. Check the process output for the actual URL.

Troubleshooting
- If you see `ModuleNotFoundError: No module named 'mcp'`, make sure the virtualenv is activated and `mcp` is installed into that environment:

```bash
source venv/bin/activate
pip install mcp
```

- If network calls to `wttr.in` fail, check network connectivity or try the tool call locally (see the direct-call example above).

Next steps
- I can add a simple test client example that hits the running MCP server if you want — tell me whether you'd like a `curl` example or a small Python client.
# mcp
