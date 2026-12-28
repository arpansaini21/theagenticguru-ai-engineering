
# Contributing to TheAgenticGuru

Thank you for your interest in contributing to
TheAgenticGuru's AI engineering learning repository.

Our mission is to make AI engineering education accessible
through free, practical, and collaborative learning resources.

## Ways to Contribute

- Create educational tutorials and practical projects.
- Improve existing code and documentation.
- Add meaningful unit tests and learning exercises.
- Report bugs and technical inaccuracies.
- Suggest improvements to the learning roadmap.

## Contribution Guidelines

- Follow the repository standards in [AGENTS.md](AGENTS.md).
- Keep each contribution focused on a clear learning objective.
- Write original or appropriately attributed content.
- Include reproducible setup and execution instructions.
- Add tests covering relevant behavior and failure scenarios.
- Do not include confidential information, employer-owned
  code, API credentials, or unauthorized third-party material.

## Contribution Workflow

1. Open or identify a relevant GitHub issue.
2. Fork the repository or create a branch if authorized.
3. Implement and validate your changes locally.
4. Commit your changes with a descriptive message.
5. Submit a pull request targeting `main`.
6. Address review feedback and required checks.

## Validation

Before submitting a Python contribution, run the applicable
checks from the tutorial or project directory:

- `uv sync --locked`
- `uv run pytest`
- `uv run ruff check .`
- `uv run ruff format --check .`

Document any checks that could not be completed.

## Educational Quality

Contributions should be technically accurate, readable,
reproducible, and appropriate for the intended learner's
experience level.

Where applicable, link the implementation to its
corresponding educational resource on
[TheAgenticGuru.com](https://theagenticguru.com).

## Licensing

By submitting a contribution, you agree that your
contribution will be licensed under the repository's
[MIT License](LICENSE).

You must have the necessary rights to submit the material.

## Community

Be respectful, constructive, and supportive of learners
and contributors from all backgrounds.

Thank you for helping build an accessible AI engineering
learning community.
