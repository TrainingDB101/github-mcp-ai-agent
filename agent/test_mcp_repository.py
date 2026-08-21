"""
Test the GitHub repository MCP tool end-to-end.
"""

from __future__ import annotations

import asyncio

from agent.mcp_client import MCPClient


OWNER = "TrainingDB101"
REPO = "shopsphere-databricks-training"


async def main() -> None:
    print("=" * 60)
    print("GitHub MCP Repository Tool Test")
    print("=" * 60)
    print()

    print(f"Repository: {OWNER}/{REPO}")
    print()
    print("Calling MCP get_repository tool...")

    client = MCPClient()

    try:
        repository = await client.get_repository(
            owner=OWNER,
            repo=REPO,
        )

        print()
        print("MCP repository request successful!")
        print()

        print("Repository data:")
        print("-" * 60)

        for key, value in repository.items():
            print(f"{key}: {value}")

        print("-" * 60)
        print()

        print("=" * 60)
        print("TEST PASSED")
        print("=" * 60)

    except Exception as exc:
        print()
        print("=" * 60)
        print("TEST FAILED")
        print("=" * 60)
        print()

        print(f"Error: {type(exc).__name__}")
        print(f"Message: {exc}")

        raise


if __name__ == "__main__":
    asyncio.run(main())