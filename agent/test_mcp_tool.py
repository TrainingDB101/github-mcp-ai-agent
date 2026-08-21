"""
Test GitHub MCP tool execution.
"""

from __future__ import annotations

import asyncio
import json

from agent.mcp_client import MCPClient


# ============================================================================
# TEST
# ============================================================================

async def main() -> None:

    print("=" * 60)
    print("GitHub MCP Tool Test")
    print("=" * 60)

    client = MCPClient()

    try:

        print()
        print("Calling get_repository...")

        result = await client.call_tool(
            name="get_repository",
            arguments={
                "owner": "TrainingDB101",
                "repo": "shopshere-databricks-training",
            },
        )

        print()
        print("Tool execution successful!")
        print()

        for content in result.content:

            if hasattr(content, "text"):
                print(content.text)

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


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    asyncio.run(main())