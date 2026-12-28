
## Prerequisites

- Python 3.12 or newer
- UV package manager

## Run Locally

Install dependencies:

```bash
uv sync --locked
```

Run the example:

```bash
uv run --locked python src/main.py
```

Run unit tests:

```bash
uv run --locked pytest
```

Validate code quality:

```bash
uv run --locked ruff check .
uv run --locked ruff format --check .
```
