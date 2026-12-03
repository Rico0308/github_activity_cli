import json
import urllib.error
import urllib.request


class ApiError(Exception):
    """Raised when the GitHub API request fails."""


def fetch_activity(github_user: str) -> list[dict]:
    url = f"https://api.github.com/users/{github_user}/events/public"
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "github-activity-cli",
        },
    )

    try:
        with urllib.request.urlopen(request) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        if error.code == 404:
            raise ApiError(f"User '{github_user}' not found.") from error
        if error.code in (403, 429):
            raise ApiError("GitHub API rate limit exceeded. Try again later.") from error
        raise ApiError(f"GitHub API error: HTTP {error.code}.") from error
    except urllib.error.URLError as error:
        raise ApiError(f"Network error: {error.reason}.") from error
    except ValueError as error:
        raise ApiError("Invalid response received from GitHub.") from error
