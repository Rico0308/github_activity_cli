def _plural(count: int, word: str) -> str:
    return f"{count} {word}" if count == 1 else f"{count} {word}s"


def format_event(event: dict) -> str:
    event_type = event.get("type", "")
    repo = event.get("repo", {}).get("name", "unknown repository")
    payload = event.get("payload", {})
    action = payload.get("action", "")

    if event_type == "PushEvent":
        count = payload.get("size", len(payload.get("commits", [])))
        if count:
            return f"Pushed {_plural(count, 'commit')} to {repo}"
        return f"Pushed to {repo}"
    if event_type == "IssuesEvent":
        return f"{action.capitalize()} an issue in {repo}"
    if event_type == "IssueCommentEvent":
        return f"Commented on an issue in {repo}"
    if event_type == "PullRequestEvent":
        return f"{action.capitalize()} a pull request in {repo}"
    if event_type == "PullRequestReviewEvent":
        return f"Reviewed a pull request in {repo}"
    if event_type == "WatchEvent":
        return f"Starred {repo}"
    if event_type == "ForkEvent":
        return f"Forked {repo}"
    if event_type == "CreateEvent":
        return f"Created a {payload.get('ref_type', 'resource')} in {repo}"
    if event_type == "DeleteEvent":
        return f"Deleted a {payload.get('ref_type', 'resource')} in {repo}"
    if event_type == "ReleaseEvent":
        return f"{action.capitalize()} a release in {repo}"
    if event_type == "PublicEvent":
        return f"Made {repo} public"

    return f"{event_type or 'Unknown event'} in {repo}"


def format_events(events: list[dict]) -> list[str]:
    return [f"- {format_event(event)}" for event in events]
