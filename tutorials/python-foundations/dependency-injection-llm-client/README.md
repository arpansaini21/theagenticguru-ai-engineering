# Dependency Injection for an LLM Client

Pass a client into `ask()` so the caller chooses how to answer a question.
The demo uses an offline echo client. The tests inject a mock to verify
the prompt without making API calls.

## Run locally

From this directory, use Python 3.10 or newer and uv.

```sh
uv run --locked python src/main.py
uv run --locked python -m unittest discover -s tests
```

The demo prints `Echo: What is dependency injection?` and both tests should pass.

## Exercise

Write a client whose `complete()` method returns a fixed answer. Pass it
to `ask()` without changing the function and test the result.
