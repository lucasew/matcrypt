# AGENTS.md

This file contains instructions for AI agents working on this repository.

## Tooling

*   **Mise**: All tasks must be executed via `mise`. Do NOT run commands directly (e.g., `pip`, `npm`, `python`) unless necessary for debugging or if `mise` delegates to them.
*   **Workspaced**: Use `workspaced` via `mise` for all linting and formatting.
    *   Lint: `mise run lint` (runs `workspaced codebase lint`)
    *   Format: `mise run fmt` (runs `workspaced codebase format`)

## CI/CD

*   The CI pipeline is defined in `.github/workflows/autorelease.yml`.
*   It uses `mise` to install dependencies and run tasks.
*   Do not create additional workflows. Consolidate into `autorelease.yml`.

## Dependencies

*   Python dependencies are managed in `requirements.txt`.
*   Use `mise run install` to install dependencies.
