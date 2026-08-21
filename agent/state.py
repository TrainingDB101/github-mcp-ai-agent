"""
State definition for the GitHub MCP AI Agent.
"""

from __future__ import annotations

from typing import Any, TypedDict


class AgentState(TypedDict, total=False):
    """
    Shared state passed between LangGraph nodes.
    """

    owner: str
    repo: str
    query: str

    history: list[dict[str, str]]

    repository_data: dict[str, Any]

    response: str

    error: str

    execution_steps: list[dict[str, Any]]