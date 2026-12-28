# Points Platform App

Points platform demo app built with [FastAPI](https://fastapi.tiangolo.com/). It is the Python sample for the Transaction Script pattern.

## Prerequisites

Install [uv](https://docs.astral.sh/uv/) once per machine. On macOS or Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

If you already manage your own Python, `pip install uv` works too. For Windows, Homebrew and other options, see the [uv installation page](https://docs.astral.sh/uv/getting-started/installation/).

You don't need to install Python separately: uv downloads the version set in `.python-version` if it is missing.

## Installation

From the repository root:

```bash
cd 01-transaction-script/python/points_platform_app
uv sync
```

This creates a virtual environment in `.venv` and installs the dependencies. You don't need to activate it, because `uv run` uses it automatically.

## Start the server

From the `points_platform_app` folder:

```bash
uv run fastapi dev
```

The server reloads when you change the code. Once it is running, open:

- App: http://127.0.0.1:8000
- API docs: http://127.0.0.1:8000/docs

Press `Ctrl+C` to stop it.

To use a different port:

```bash
uv run fastapi dev --port 8001
```
