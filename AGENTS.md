# Repository Guidelines

## Architecture Principles

- Use lowercase, hyphen-separated directory names such as `document-search`.
- Organize tutorials by technical domain.
- Manage dependencies independently for each tutorial or project.
- Link each implementation’s README to its corresponding article on [TheAgenticGuru.com](https://theagenticguru.com).
- Keep completed implementations accessible on `main`.
- Create directories only when you have content to add.

## Project Structure

Match tutorials to the root README’s learning paths, such as `tutorials/python-foundations/` or `tutorials/rag/`. Group projects by prerequisite knowledge under `projects/beginner/`, `projects/intermediate/`, or `projects/advanced/`.

Give each example its own directory and README. Store sample inputs and diagrams in `assets/`. Remove existing `.gitkeep` files when adding content.

## Proposed Engineering Standards

| Component | Standard |
| --- | --- |
| Language | Python |
| Compatibility baseline | Python 3.12 (proposed) |
| Dependency management | uv |
| Project configuration | `pyproject.toml` |
| Dependency locking | `uv.lock` |
| Unit testing | pytest |
| Formatting and linting | Ruff |
| Code layout | `src/` and `tests/` |
| Documentation | Markdown |
| Version control | Git and GitHub |
| CI/CD | GitHub Actions |
| Code license | MIT |

Python 3.12 is provisional. Follow each example’s `requires-python` setting until the baseline is finalized.

## Local Development

Use uv for Python dependency and environment management.

Each tutorial or project must maintain its own `pyproject.toml` and `uv.lock`.

Run commands from the relevant tutorial or project directory.

- `uv sync --locked` installs locked dependencies.
- `uv run pytest` executes unit tests.
- `uv run ruff check .` performs linting.
- `uv run ruff format --check .` validates formatting.

Document prerequisites, execution commands, and expected outputs in each implementation's README.

## Coding Style and Naming

- Follow PEP 8.
- Use `snake_case` for Python functions and modules.
- Use `PascalCase` for classes.
- Use descriptive names and appropriate type hints.
- Prefer simple, readable, testable implementations.
- Use Ruff for code formatting and linting.

## Testing

- Use pytest as the standard testing framework.
- Place tests inside the local `tests/` directory.
- Cover expected behavior and relevant failure scenarios.
- Mock external APIs and LLM calls during unit testing.
- Unit tests must not require API credentials, network access, or paid services.

## Commits and Pull Requests

Use short, action-oriented commit subjects like the existing “Revise README for TheAgenticGuru project”. Keep each change focused on one learning objective.

In the pull request, explain what learners will build, link related issues, and list the commands you verified. Include sample output or a screenshot when it helps reviewers confirm the result. Keep API keys out of code, logs, and screenshots.
