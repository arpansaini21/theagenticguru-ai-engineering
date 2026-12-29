
# Dependency Injection in Python: Build a Testable LLM Client

| Field | Value |
|---|---|
| Article ID | TAG-2027-001 |
| Knowledge Domain | Python Software Engineering |
| Difficulty | Intermediate |
| Primary Concept | Dependency Injection |
| Project | AI-Powered Ticket Classification System |

## Overview

AI-powered applications often depend on external LLM
providers. Directly coupling business logic to a specific
provider makes applications difficult to maintain, extend,
and test.

This example demonstrates how Dependency Injection enables
the development of a loosely coupled, provider-independent,
and testable AI application using a ticket classification
system as a practical use case.

The example uses an offline LLM client and test doubles
to demonstrate the architecture without requiring API
credentials, network access, or paid LLM services.

## Problem Statement

A ticket classification system must analyze incoming
support tickets and determine the appropriate support team.

The application should allow different LLM providers to be
used interchangeably without requiring changes to its
core ticket classification logic.

## Business Requirements

| ID | Requirement |
|---|---|
| BR-001 | The application must accept a support ticket description and return the appropriate support team. |
| BR-002 | The application must support interchangeable LLM providers for ticket classification. |
| BR-003 | Adding a new LLM provider must not require modifying core business logic. |
| BR-004 | The application must be testable without making actual LLM API calls. |

## Engineering Problems and Concepts

| Engineering Problem | Concept to Learn |
|---|---|
| Build a ticket classification service that uses an LLM object through a has-a relationship. | Composition |
| Define a standardized contract that every LLM provider must implement. | Abstraction (Abstract Classes) |
| Pass an LLM object into the service from outside instead of creating it internally. | Dependency Injection |
| Make business logic depend on the BaseLLM abstraction rather than a concrete provider. | Dependency Inversion Principle |
| Test ticket classification without making actual LLM API calls or incurring API costs. | Fake Objects and Unit Testing |

## Learning Objectives

By the end of this example, readers should be able to:

- Understand the engineering problems addressed by
  Dependency Injection.
- Define a common interface for interchangeable LLM providers.
- Apply constructor-based dependency injection.
- Separate business logic from provider-specific implementations.
- Test application behavior using fake or mock LLM dependencies.

## Prerequisites

- Python 3.12 or newer
- uv package manager
- Basic understanding of Python classes and functions
- Familiarity with object-oriented programming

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

## Code Quality

Run linting:

```bash
uv run --locked ruff check .
```

Validate code formatting:

```bash
uv run --locked ruff format --check .
```

## Exercise

Create a `FakeLLM` class that implements the `BaseLLM`
abstraction.

Its `generate()` method should return a predefined support
team without making an actual LLM API call.

Inject the `FakeLLM` object into `TicketService` through
constructor injection without modifying the existing
business logic.

Write a unit test to verify that the `assign_ticket()`
method returns the expected support team.

### Acceptance Criteria

- FakeLLM implements the BaseLLM contract.
- TicketService accepts FakeLLM through constructor injection.
- No changes are required to the existing business logic.
- No external LLM API calls are made.
- The unit test verifies the expected support team.

## Scope and Limitations

This example focuses on software architecture and
Dependency Injection rather than LLM classification accuracy.

Production LLM integration, structured outputs, error
handling, and classification performance evaluation will
be covered in subsequent learning examples.

## Related Learning Resource

The corresponding educational article is planned for
publication on [TheAgenticGuru](https://theagenticguru.com).

## References

- [Martin Fowler — Inversion of Control Containers and the Dependency Injection Pattern](https://martinfowler.com/articles/injection.html)
- [Python Documentation — Abstract Base Classes](https://docs.python.org/3.12/library/abc.html)
- [Python Documentation — unittest.mock](https://docs.python.org/3.12/library/unittest.mock.html)
