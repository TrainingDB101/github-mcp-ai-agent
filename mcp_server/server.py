"""
GitHub MCP Server.

Provides GitHub repository tools through
the Model Context Protocol.
"""

from __future__ import annotations

import json
import logging

from mcp.server import MCPServer

from config.settings import GITHUB_TOKEN
from github.client import GitHubClient


# ============================================================================
# LOGGING
# ============================================================================

logging.basicConfig(
    level=logging.INFO,
)

logger = logging.getLogger(
    "github-mcp-server"
)


# ============================================================================
# MCP SERVER
# ============================================================================

mcp = MCPServer(
    "GitHub MCP Server"
)


# ============================================================================
# GITHUB CLIENT
# ============================================================================

github_client = GitHubClient(
    token=GITHUB_TOKEN
)


# ============================================================================
# GET REPOSITORY
# ============================================================================

@mcp.tool()
def get_repository(
    owner: str,
    repo: str,
) -> str:
    """
    Get information about a GitHub repository.

    Args:
        owner: GitHub repository owner.
        repo: GitHub repository name.

    Returns:
        Repository information as a JSON string.
    """

    logger.info(
        "MCP tool called: get_repository %s/%s",
        owner,
        repo,
    )

    repository = github_client.get_repository(
        owner=owner,
        repo=repo,
    )

    if not isinstance(repository, dict):
        raise TypeError(
            "GitHubClient.get_repository() "
            "must return a dictionary."
        )

    response = {
        "name": repository.get("name"),
        "full_name": repository.get("full_name"),
        "description": repository.get("description"),
        "private": repository.get("private"),
        "default_branch": repository.get(
            "default_branch"
        ),
        "html_url": repository.get(
            "html_url"
        ),
        "language": repository.get(
            "language"
        ),
        "forks_count": repository.get(
            "forks_count"
        ),
        "stargazers_count": repository.get(
            "stargazers_count"
        ),
        "open_issues_count": repository.get(
            "open_issues_count"
        ),
    }

    return json.dumps(
        response,
        ensure_ascii=False,
    )


# ============================================================================
# SERVER ENTRY POINT
# ============================================================================

if __name__ == "__main__":

    logger.info(
        "Starting GitHub MCP Server..."
    )

    mcp.run(
        transport="stdio"
    )