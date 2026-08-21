"""
Main application entry point for the GitHub MCP AI Agent.
"""

from __future__ import annotations

import asyncio

from agent.graph import agent_graph


async def run_agent(
    query: str,
    owner: str = "TrainingDB101",
    repo: str = "shopsphere-databricks-training",
    history: list[dict[str, str]] | None = None,
) -> dict:
    """
    Execute the GitHub MCP AI Agent.
    """

    query = query.strip()
    owner = owner.strip()
    repo = repo.strip()

    if not query:
        raise ValueError(
            "Query cannot be empty."
        )

    if not owner:
        raise ValueError(
            "GitHub repository owner is required."
        )

    if not repo:
        raise ValueError(
            "GitHub repository name is required."
        )

    result = await agent_graph.ainvoke(
        {
            "owner": owner,
            "repo": repo,
            "query": query,
            "history": history or [],
            "execution_steps": [],
        }
    )

    return result


async def main() -> None:
    """
    Run the agent from the command line.
    """

    print("=" * 60)
    print("GitHub MCP AI Agent")
    print("=" * 60)

    query = (
        "Give me an overview of the GitHub repository."
    )

    result = await run_agent(
        query=query,
        owner="TrainingDB101",
        repo="shopsphere-databricks-training",
    )

    print()
    print("Agent Response:")
    print("-" * 60)
    print(
        result.get(
            "response",
            "No response returned.",
        )
    )
    print("-" * 60)


if __name__ == "__main__":
    asyncio.run(main())