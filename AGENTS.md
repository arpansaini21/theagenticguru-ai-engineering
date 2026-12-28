# Repository Guidelines

## Architecture Principles

- Use lowercase, hyphen-separated directory names such as `document-search`.
- Organize tutorials by technical domain.
- Manage dependencies independently for each tutorial or project.
- Link each implementation’s README to its corresponding article on [TheAgenticGuru.com](https://theagenticguru.com).
- Keep completed implementations accessible on `main`.
- Create directories only when you have content to add.

## Project Structure

The root `README.md` outlines six learning paths. Place tutorials under the matching topic in `tutorials/`, such as `tutorials/python-foundations/` or `tutorials/rag/`. Place standalone projects under `projects/beginner/`, `projects/intermediate/`, or `projects/advanced/` based on the knowledge learners need to get started.

Give each example its own directory with a `README.md`, source files, and any required dependencies listed in a manifest. Keep tests in a local `tests/` directory and sample inputs or diagrams in `assets/`. Remove any existing `.gitkeep` when adding its first substantive file.

## Local Development

The repository has no shared build or run command. Document prerequisites, setup steps, and expected output in each example’s README. For a Python example with `requirements.txt` and `main.py`, run these commands from its directory.

- `python3 -m venv .venv` creates an isolated environment.
- `source .venv/bin/activate` activates it in Bash or Zsh.
- `python -m pip install -r requirements.txt` installs dependencies.
- `python main.py` runs the example.

## Coding Style and Naming

Follow PEP 8 for Python. Use four spaces per indentation level, `snake_case` for modules and functions, and `PascalCase` for classes. No repository-wide formatter or linter is configured.

## Testing

No shared test framework or coverage threshold is configured. For Python examples using the standard library, name files `test_*.py` and run `python -m unittest discover -s tests`. Cover the documented workflow and at least one failure case. Mock external model calls so tests can run without credentials or charges.

## Commits and Pull Requests

Use short, action-oriented commit subjects like the existing “Revise README for TheAgenticGuru project”. Keep each change focused on one learning objective.

In the pull request, explain what learners will build, link related issues, and list the commands you verified. Include sample output or a screenshot when it helps reviewers confirm the result. Keep API keys out of code, logs, and screenshots.
