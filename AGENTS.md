# Repository Guidelines

## Project Structure

Put ticket providers in `src/tibian/sources/` and announcement destinations
in `src/tibian/targets/`. Mirror this layout under `tests/`. When configuration
options change, update both `config.example.yaml` and `README.rst`.

## Local Development

Run `uv sync` to install dependencies and `uv build` to build the package.

To preview announcements locally, copy `config.example.yaml` to `config.yaml`
in your working directory. Configure a ticket source and keep **only the
`stdout` destination** before running `uv run tibian`. The example also
includes a Teams destination. Keep credentials and webhook URLs out of Git.

## Style and Testing

Support Python 3.11 through 3.15. Ruff uses a 100-character line limit,
and production code must pass strict mypy checks.

- Run `uv run pre-commit run --all-files` to check the entire repository.
- Run `uv run ./scripts/test.sh` to run pytest with branch coverage as CI does.

Use `freezegun` for date-sensitive tests and `requests-mock` for HTTP integrations.

## Commits and Pull Requests

Make one atomic commit per logical change. For example, separate a Python
version bump from refactoring that uses newer syntax.

Use short, imperative commit subjects with prefixes such as `feat:`, `fix:`,
or `chore:`. Include sample stdout in pull requests that change announcement text.

## Task Completion

Commit each completed task on a dedicated local Git branch
or create a Jujutsu bookmark pointing to the finished commit.
