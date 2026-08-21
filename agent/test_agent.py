"""
Functional test for the LangGraph GitHub MCP AI Agent.
"""

from __future__ import annotations

import asyncio

from agent.agent import run_agent


async def main() -> None:

    print("=" * 60)
    print("LangGraph Agent Functional Test")
    print("=" * 60)

    query = (
        "Give me an overview of the GitHub repository."
    )

    print()
    print(f"Query: {query}")
    print()
    print("Running agent...")
    print()

    try:

        response = await run_agent(query)

        print("SUCCESS")
        print("-" * 60)
        print(response)
        print("-" * 60)

    except Exception as exc:

        print("FAILED")
        print("-" * 60)
        print(f"{type(exc).__name__}: {exc}")
        print("-" * 60)

        raise


if __name__ == "__main__":
    asyncio.run(main())