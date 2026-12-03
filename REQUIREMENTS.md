# Requirements

Source: https://roadmap.sh/projects/github-user-activity

## Goal

A command line interface that fetches the recent public activity of a GitHub user and displays it in the terminal.

## Functional requirements

1. The CLI accepts the GitHub username as a positional argument:
   ```
   github-activity <username>
   ```
2. It fetches the user's recent events from the GitHub API:
   `https://api.github.com/users/<username>/events`
3. It prints a human-readable summary of each event, for example:
   ```
   - Pushed 3 commits to kamranahmedse/developer-roadmap
   - Opened a new issue in kamranahmedse/developer-roadmap
   - Starred kamranahmedse/developer-roadmap
   ```
4. It supports the common event types: `PushEvent`, `IssuesEvent`, `IssueCommentEvent`, `PullRequestEvent`, `WatchEvent`, `ForkEvent`, `CreateEvent`, `DeleteEvent`. Unknown types are shown with a generic message.
5. It exits with a non-zero status code on failure.

## Error handling

- Missing username: print usage and exit.
- Unknown user (HTTP 404): print a clear "user not found" message.
- Rate limit or other HTTP errors (403, 5xx): print a clear message with the status code.
- Network failure or invalid JSON: print a clear message, never a raw traceback.
- User without recent activity: print "No recent activity found".

## Non-functional requirements

- Use only the Python standard library (`urllib`, `json`, `argparse`); no external API clients or HTTP libraries.
- Python 3.10+.
- Separate concerns: API client, event formatting, and CLI entry point.
- No automated tests; the CLI is verified manually.

## Out of scope (possible extensions)

- Caching fetched data.
- Filtering by event type.
- Authentication with a token to raise rate limits.
- Pagination beyond the first page of events.
