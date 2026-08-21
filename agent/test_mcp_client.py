"""
Test the connection between the agent and GitHub MCP server.
"""

from __future__ import annotations

import asyncio

from agent.mcp_client import MCPClient


# ============================================================================
# TEST
# ============================================================================

async def main() -> None:
    print("=" * 60)
    print("Agent -> MCP Connection Test")
    print("=" * 60)
    print()

    print("Connecting to GitHub MCP server...")

    client = MCPClient()

    try:
        # MCPClient.list_tools() already returns list[str]
        tools = await client.list_tools()

        print()
        print("MCP connection successful!")
        print()

        print("Available MCP tools:")

        if not tools:
            print("  No tools found.")
        else:
            for tool_name in tools:
                print(f"  - {tool_name}")

        print()

        # Verify that the expected tool exists
        if "get_repository" not in tools:
            raise RuntimeError(
                "Expected MCP tool 'get_repository' was not found."
            )

        print("Expected tool 'get_repository' found.")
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