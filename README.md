# github_activity_cli

A simple command line tool that shows the recent public activity of any GitHub user, straight from your terminal.

Project idea: [GitHub User Activity](https://roadmap.sh/projects/github-user-activity) (roadmap.sh). See [REQUIREMENTS.md](REQUIREMENTS.md) for the full specification.

## Features

- Fetches recent events from the GitHub API (`/users/<username>/events`).
- Prints a readable summary per event (pushes, issues, pull requests, stars, forks, and more).
- Clear error messages for unknown users, rate limits, and network failures.
- No third-party dependencies: standard library only.

## Installation (local)

Requires [uv](https://docs.astral.sh/uv/).

```bash
git clone <repository-url>
cd github_activity_cli

# install the CLI globally, so `github-activity` is available in your shell
uv tool install .
```

After every code change, reinstall to pick up the latest version:

```bash
uv tool install --reinstall .
```

No third-party dependencies are downloaded: the project uses only the standard library.

> Note: this requires a `pyproject.toml` with a console script entry point (`github-activity`), which is part of the implementation and does not exist yet.

## Usage

```bash
github-activity <username>
```

Example output:

```
- Pushed 3 commits to kamranahmedse/developer-roadmap
- Opened a new issue in kamranahmedse/developer-roadmap
- Starred kamranahmedse/developer-roadmap
```

## Requirements

- Python 3.10+

## Development

Planned structure:

```
github_activity_cli/
├── api.py        # GitHub API client
├── formatter.py  # event -> message
└── cli.py        # argument parsing and entry point
```

## Status

Work in progress. Implementation follows [REQUIREMENTS.md](REQUIREMENTS.md).
