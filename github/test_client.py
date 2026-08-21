"""
Functional tests for GitHubClient.

Run with:

    python -m github.test_client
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
    """Run GitHub client functional tests."""

    print("=" * 60)
    print("GitHub Client Functional Test")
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

    # ------------------------------------------------------------------
    # Test 1: Authentication
    # ------------------------------------------------------------------

    print()
    print("Test 1: GitHub authentication...")

    user = client.test_connection()

    print("Authentication: SUCCESS")
    print(f"Authenticated user: {user.get('login')}")

    # ------------------------------------------------------------------
    # Test 2: Repository retrieval
    # ------------------------------------------------------------------

    print()
    print(
        "Test 2: Repository retrieval..."
    )

    repository = client.get_repository(
        owner=GITHUB_OWNER,
        repo=GITHUB_REPO,
    )

    print("Repository retrieval: SUCCESS")
    print(
        f"Repository: "
        f"{repository.get('full_name')}"
    )

    # ------------------------------------------------------------------
    # Test 3: Repository fields
    # ------------------------------------------------------------------

    print()
    print(
        "Test 3: Repository response validation..."
    )

    required_fields = [
        "name",
        "full_name",
        "private",
        "default_branch",
        "html_url",
    ]

    missing_fields = [
        field
        for field in required_fields
        if field not in repository
    ]

    if missing_fields:
        raise AssertionError(
            "Repository response is missing fields: "
            + ", ".join(missing_fields)
        )

    print("Repository response validation: SUCCESS")

    # ------------------------------------------------------------------
    # Final result
    # ------------------------------------------------------------------

    print()
    print("=" * 60)
    print("ALL GITHUB CLIENT TESTS PASSED")
    print("=" * 60)


if __name__ == "__main__":
    main()