"""
GitHub API client.

Provides a small wrapper around the GitHub REST API.
"""

from __future__ import annotations

from typing import Any

import requests

from github.exceptions import (
    GitHubAPIError,
    GitHubAuthenticationError,
    GitHubNotFoundError,
)


class GitHubClient:
    """Client for communicating with the GitHub REST API."""

    BASE_URL = "https://api.github.com"

    def __init__(self, token: str) -> None:
        """Initialize the GitHub client."""

        if not token:
            raise ValueError("GitHub token cannot be empty.")

        self.token = token

        self.headers = {
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {self.token}",
            "X-GitHub-Api-Version": "2022-11-28",
        }

    def _request(
        self,
        method: str,
        endpoint: str,
        **kwargs: Any,
    ) -> Any:
        """Send a request to the GitHub API."""

        url = f"{self.BASE_URL}{endpoint}"

        try:
            response = requests.request(
                method=method,
                url=url,
                headers=self.headers,
                timeout=30,
                **kwargs,
            )
        except requests.RequestException as exc:
            raise GitHubAPIError(
                f"GitHub API request failed: {exc}"
            ) from exc

        if response.status_code in (401, 403):
            raise GitHubAuthenticationError(
                f"GitHub authentication/authorization failed: "
                f"{response.status_code} - {response.text}"
            )

        if response.status_code == 404:
            raise GitHubNotFoundError(
                f"GitHub resource not found: {endpoint}"
            )

        if not response.ok:
            raise GitHubAPIError(
                f"GitHub API error: "
                f"{response.status_code} - {response.text}"
            )

        try:
            return response.json()
        except ValueError as exc:
            raise GitHubAPIError(
                "GitHub API returned invalid JSON."
            ) from exc

    def get_repository(
        self,
        owner: str,
        repo: str,
    ) -> dict[str, Any]:
        """Get information about a GitHub repository."""

        if not owner.strip():
            raise ValueError("Repository owner cannot be empty.")

        if not repo.strip():
            raise ValueError("Repository name cannot be empty.")

        result = self._request(
            "GET",
            f"/repos/{owner}/{repo}",
        )

        if not isinstance(result, dict):
            raise GitHubAPIError(
                "Unexpected GitHub repository response."
            )

        return result

    def test_connection(self) -> dict[str, Any]:
        """Test authentication against GitHub."""

        result = self._request("GET", "/user")

        if not isinstance(result, dict):
            raise GitHubAPIError(
                "Unexpected GitHub user response."
            )

        return result