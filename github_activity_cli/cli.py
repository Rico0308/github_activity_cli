import argparse
import sys

from github_activity_cli.api import ApiError, fetch_activity
from github_activity_cli.formatter import format_events


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="github-activity",
        description="List the github user activity.",
        epilog=(
            "examples:\n"
            "  github-activity kamranahmedse\n"
            "  github-activity torvalds\n"
            "\n"
            "Run 'github-activity -h' for help."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("username", help="GitHub username")

    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        events = fetch_activity(args.username)
    except ApiError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    if not events:
        print(f"No recent public activity for '{args.username}'.")
        return 0

    events.sort(key=lambda event: event["created_at"], reverse=True)
    print("\n".join(format_events(events)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
