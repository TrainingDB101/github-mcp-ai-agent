"""
LangGraph workflow for the GitHub MCP AI Agent.
"""

from __future__ import annotations

import json
from typing import Any

from langgraph.graph import END, START, StateGraph

from agent.mcp_client import MCPClient
from agent.state import AgentState
from backend.gemini_client import GeminiClient


def _add_step(
    state: AgentState,
    name: str,
    status: str,
    detail: str = "",
) -> list[dict[str, Any]]:
    """
    Add an execution step without mutating the original list.
    """

    steps = list(
        state.get(
            "execution_steps",
            [],
        )
    )

    steps.append(
        {
            "name": name,
            "status": status,
            "detail": detail,
        }
    )

    return steps


async def github_node(
    state: AgentState,
) -> AgentState:
    """
    Retrieve repository information through MCP.
    """

    query = state.get("query", "").strip()
    owner = state.get("owner", "").strip()
    repo = state.get("repo", "").strip()

    if not query:
        return {
            **state,
            "error": "Query cannot be empty.",
            "execution_steps": _add_step(
                state,
                "MCP Client",
                "error",
                "Query cannot be empty.",
            ),
        }

    if not owner:
        return {
            **state,
            "error": "GitHub repository owner is required.",
            "execution_steps": _add_step(
                state,
                "MCP Client",
                "error",
                "Repository owner is missing.",
            ),
        }

    if not repo:
        return {
            **state,
            "error": "GitHub repository name is required.",
            "execution_steps": _add_step(
                state,
                "MCP Client",
                "error",
                "Repository name is missing.",
            ),
        }

    steps = list(
        state.get(
            "execution_steps",
            [],
        )
    )

    steps.extend(
        [
            {
                "name": "User Question",
                "status": "completed",
                "detail": query,
            },
            {
                "name": "LangGraph",
                "status": "completed",
                "detail": "Routing request to GitHub MCP.",
            },
            {
                "name": "MCP Client",
                "status": "running",
                "detail": "Connecting to MCP server.",
            },
            {
                "name": "MCP Server",
                "status": "running",
                "detail": "Initializing MCP session.",
            },
            {
                "name": "GitHub API",
                "status": "running",
                "detail": f"Reading {owner}/{repo}.",
            },
        ]
    )

    client = MCPClient()

    try:
        repository = await client.get_repository(
            owner=owner,
            repo=repo,
        )

        steps.extend(
            [
                {
                    "name": "GitHub API",
                    "status": "completed",
                    "detail": f"Repository data received for {owner}/{repo}.",
                },
                {
                    "name": "MCP Server",
                    "status": "completed",
                    "detail": "Tool execution completed.",
                },
                {
                    "name": "MCP Client",
                    "status": "completed",
                    "detail": "MCP response received.",
                },
            ]
        )

        return {
            **state,
            "repository_data": repository,
            "execution_steps": steps,
        }

    except Exception as exc:

        steps.extend(
            [
                {
                    "name": "GitHub API",
                    "status": "error",
                    "detail": str(exc),
                },
                {
                    "name": "MCP Server",
                    "status": "error",
                    "detail": "MCP request failed.",
                },
                {
                    "name": "MCP Client",
                    "status": "error",
                    "detail": str(exc),
                },
            ]
        )
        
    error_message = str(exc)

    if "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:
        friendly_message = (
            "Gemini API quota has been exhausted. "
            "The GitHub repository data was retrieved successfully, "
            "but Gemini could not generate the final response. "
            "Please wait for the quota to reset or configure "
            "a higher Gemini API quota."
        )
    else:
        friendly_message = (
            f"Gemini generation failed: {error_message}"
        )

    return {
        **state,
        "response": friendly_message,
    }


async def gemini_node(
    state: AgentState,
) -> AgentState:
    """
    Generate the final response using Gemini.
    """

    error = state.get("error")

    if error:
        steps = _add_step(
            state,
            "Gemini",
            "skipped",
            "Gemini was not called because the MCP request failed.",
        )

        return {
            **state,
            "response": error,
            "execution_steps": steps,
        }

    query = state.get("query", "").strip()

    repository_data = state.get(
        "repository_data",
        {},
    )

    history = state.get(
        "history",
        [],
    )

    history_text = ""

    if history:
        history_text = "\n".join(
            [
                (
                    f"{message.get('role', 'user').title()}: "
                    f"{message.get('content', '')}"
                )
                for message in history[-10:]
            ]
        )

    prompt = f"""
You are a GitHub repository analysis assistant.

You are helping the user analyze this GitHub repository:

Repository:
{state.get("owner", "")}/{state.get("repo", "")}

Previous conversation:
{history_text if history_text else "No previous conversation."}

Current user question:
{query}

Repository information retrieved through MCP:
{json.dumps(repository_data, indent=2, default=str)}

Instructions:

1. Answer the user's current question directly.
2. Use the repository information supplied above for repository-specific facts.
3. Use the previous conversation to understand follow-up questions.
4. Do not invent repository information.
5. If the supplied repository data does not contain enough information,
   clearly say that the requested information is not available.
6. Keep the answer concise but useful.
7. When the user asks a follow-up question such as:
   "What about its language?"
   understand that "its" refers to the repository currently being discussed.
"""

    steps = list(
        state.get(
            "execution_steps",
            [],
        )
    )

    steps.append(
        {
            "name": "Gemini",
            "status": "running",
            "detail": "Generating repository-aware response.",
        }
    )

    client = GeminiClient()

    try:
        response = client.generate(prompt)

        steps[-1] = {
            "name": "Gemini",
            "status": "completed",
            "detail": "Response generated successfully.",
        }

        return {
            **state,
            "response": response,
            "execution_steps": steps,
        }

    except Exception as exc:

        steps[-1] = {
            "name": "Gemini",
            "status": "error",
            "detail": str(exc),
        }

        return {
            **state,
            "response": f"Gemini generation failed: {exc}",
            "execution_steps": steps,
        }


def build_graph() -> Any:
    """
    Build and compile the LangGraph workflow.
    """

    workflow = StateGraph(AgentState)

    workflow.add_node(
        "github",
        github_node,
    )

    workflow.add_node(
        "gemini",
        gemini_node,
    )

    workflow.add_edge(
        START,
        "github",
    )

    workflow.add_edge(
        "github",
        "gemini",
    )

    workflow.add_edge(
        "gemini",
        END,
    )

    return workflow.compile()


agent_graph = build_graph()