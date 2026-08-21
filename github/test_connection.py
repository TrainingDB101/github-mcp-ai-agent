"""
Test GitHub API connectivity.

Run with:

    python -m github.test_connection
"""

from __future__ import annotations

from config.settings import (
    GITHUB_OWNER,
    GITHUB_REPO,
    GITHUB_TOKEN,
)
from config.validation import validate_configuration
from github.client import GitHubClient


def main() -> None:
    """Test GitHub API connectivity."""

    print("=" * 60)
    print("GitHub API Connection Test")
    print("=" * 60)

    print()
    print("Validating configuration...")

    validate_configuration()

    print("Configuration: OK")

    print()
    print("Creating GitHub client...")

    client = GitHubClient(
        token=GITHUB_TOKEN,
    )

    print("GitHub client: OK")

    print()
    print(
        f"Testing repository: "
        f"{GITHUB_OWNER}/{GITHUB_REPO}"
    )

    repository = client.get_repository(
        owner=GITHUB_OWNER,
        repo=GITHUB_REPO,
    )

    print()
    print("GitHub API connection: SUCCESS")
    print()
    print(f"Repository name : {repository.get('name')}")
    print(f"Full name       : {repository.get('full_name')}")
    print(f"Private         : {repository.get('private')}")
    print(
        f"Default branch  : "
        f"{repository.get('default_branch')}"
    )
    print(f"URL             : {repository.get('html_url')}")
    print()
    print("=" * 60)
    print("Connection test completed successfully.")
    print("=" * 60)


if __name__ == "__main__":
    main()