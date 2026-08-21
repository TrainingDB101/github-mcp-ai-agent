"""
Custom exceptions for the GitHub client.
"""


class GitHubClientError(Exception):
    """Base exception for GitHub client errors."""


class GitHubAuthenticationError(GitHubClientError):
    """Raised when GitHub authentication fails."""


class GitHubNotFoundError(GitHubClientError):
    """Raised when a GitHub resource is not found."""


class GitHubAPIError(GitHubClientError):
    """Raised when the GitHub API returns an unexpected error."""