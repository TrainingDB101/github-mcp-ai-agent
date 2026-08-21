"""
Functional test for the GitHub MCP Server.

Starts the MCP server as a subprocess and communicates
with it through the MCP stdio transport.
"""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

from mcp import ClientSession
from mcp import StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import TextContent


# ============================================================================
# PROJECT ROOT
# ============================================================================

PROJECT_ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)


# ============================================================================
# TEST REPOSITORY
# ============================================================================

OWNER = "TrainingDB101"

REPO = "shopsphere-databricks-training"


# ============================================================================
# MAIN TEST
# ============================================================================

async def main() -> None:

    print("=" * 70)
    print("GitHub MCP Server Functional Test")
    print("=" * 70)

    print()
    print("Starting MCP server...")

    server_parameters = StdioServerParameters(
        command=sys.executable,
        args=[
            "-m",
            "mcp_server.server",
        ],
        cwd=str(PROJECT_ROOT),
    )

    async with stdio_client(
        server_parameters
    ) as (
        read_stream,
        write_stream,
    ):

        print(
            "Connected to MCP server."
        )

        async with ClientSession(
            read_stream,
            write_stream,
        ) as session:

            # ================================================================
            # INITIALIZE
            # ================================================================

            await session.initialize()

            # ================================================================
            # LIST TOOLS
            # ================================================================

            print()
            print("Available MCP tools:")

            tools_result = (
                await session.list_tools()
            )

            for tool in tools_result.tools:

                print(
                    f"  - {tool.name}"
                )

            # ================================================================
            # VERIFY GET_REPOSITORY
            # ================================================================

            tool_names = {
                tool.name
                for tool in tools_result.tools
            }

            if "get_repository" not in tool_names:

                raise RuntimeError(
                    "get_repository tool was not registered."
                )

            # ================================================================
            # CALL GET_REPOSITORY
            # ================================================================

            print()
            print(
                "Testing get_repository..."
            )

            result = await session.call_tool(
                "get_repository",
                arguments={
                    "owner": OWNER,
                    "repo": REPO,
                },
            )

            # ================================================================
            # CHECK TOOL RESULT
            #
            # IMPORTANT:
            # Python SDK property = is_error
            # MCP wire field       = isError
            # ================================================================

            if result.is_error:

                print()
                print(
                    "MCP tool returned an error."
                )

                for content in result.content:

                    if isinstance(
                        content,
                        TextContent,
                    ):

                        print(
                            content.text
                        )

                    else:

                        print(
                            content
                        )

                raise RuntimeError(
                    "get_repository tool execution failed."
                )

            # ================================================================
            # DISPLAY RESULT
            # ================================================================

            print()
            print("Tool result:")

            for content in result.content:

                if isinstance(
                    content,
                    TextContent,
                ):

                    print(
                        content.text
                    )

                else:

                    print(
                        content
                    )

            # ================================================================
            # SUCCESS
            # ================================================================

            print()
            print("=" * 70)
            print(
                "MCP SERVER TEST PASSED"
            )
            print("=" * 70)


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":

    asyncio.run(
        main()
    )