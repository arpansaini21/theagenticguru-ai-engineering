
# Changelog

All notable changes to TheAgenticGuru AI Engineering will be documented in this file.

This project follows Semantic Versioning.

## [Unreleased]

### Added

- Added tutorial `TAG-2027-001`: Dependency Injection in Python —
  Build a Testable LLM Client.
- Introduced the `BaseLLM` abstract class to standardize LLM provider behavior.
- Implemented simulated OpenAI, Claude, and fake LLM clients
  without requiring API credentials.
- Implemented `TicketService` using constructor-based dependency injection.
- Added seven unit tests covering ticket classification and LLM interactions.
- Added tutorial documentation, learning objectives, and a hands-on exercise.

## [0.1.0] - 2026-12-27

### Added

- Initial AI engineering learning roadmap.
- Repository architecture for tutorials and practical projects.
- Standardized Python 3.12 and UV configuration.
- Initial dependency injection learning example.
- Automated testing with Pytest.
- Code linting and formatting with Ruff.
- Engineering and contribution guidelines.
- Community Code of Conduct.
- Security policy.
- Pull request and issue templates.
- Automated CI validation using GitHub Actions.

### Changed

- Renamed the repository to theagenticguru-ai-engineering.
- Updated repository description and discovery topics.
- Established integration with TheAgenticGuru.com.
- Updated project documentation to reflect the educational
  and community-driven mission.

### Security

- Configured secret scanning and push protection.
- Configured dependency monitoring and security updates.
- Established CodeQL security analysis.
