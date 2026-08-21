"""
MCP client used by the LangGraph agent.

A fresh stdio MCP connection is created for each operation.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


PROJECT_ROOT = Path(__file__).resolve().parent.parent


class MCPClient:
    """
    Lightweight MCP client for the GitHub MCP server.
    """

    def __init__(self) -> None:

        self.server_parameters = StdioServerParameters(
            command=sys.executable,
            args=[
                "-m",
                "mcp_server.server",
            ],
            env=self._build_environment(),
        )

    @staticmethod
    def _build_environment() -> dict[str, str]:
        """
        Build the environment used by the MCP subprocess.
        """

        environment = os.environ.copy()

        existing_pythonpath = environment.get(
            "PYTHONPATH"
        )

        if existing_pythonpath:

            environment["PYTHONPATH"] = (
                f"{PROJECT_ROOT}"
                f"{os.pathsep}"
                f"{existing_pythonpath}"
            )

        else:

            environment["PYTHONPATH"] = str(
                PROJECT_ROOT
            )

        return environment

    async def list_tools(self) -> list[str]:
        """
        Return the names of tools exposed by the MCP server.
        """

        async with stdio_client(
            self.server_parameters
        ) as (
            read_stream,
            write_stream,
        ):

            async with ClientSession(
                read_stream,
                write_stream,
            ) as session:

                await session.initialize()

                result = await session.list_tools()

                return [
                    tool.name
                    for tool in result.tools
                ]

    async def get_repository(
        self,
        owner: str,
        repo: str,
    ) -> dict[str, Any]:
        """
        Call the MCP get_repository tool.
        """

        async with stdio_client(
            self.server_parameters
        ) as (
            read_stream,
            write_stream,
        ):

            async with ClientSession(
                read_stream,
                write_stream,
            ) as session:

                await session.initialize()

                result = await session.call_tool(
                    "get_repository",
                    arguments={
                        "owner": owner,
                        "repo": repo,
                    },
                )

                if result.is_error:

                    raise RuntimeError(
                        self._extract_error(result)
                    )

                return self._extract_repository_data(
                    result
                )

    @staticmethod
    def _extract_error(
        result: Any,
    ) -> str:
        """
        Extract an MCP tool error safely.
        """

        if not result.content:

            return "MCP tool execution failed."

        messages: list[str] = []

        for item in result.content:

            text = getattr(
                item,
                "text",
                None,
            )

            if text:
                messages.append(text)

        if messages:
            return " ".join(messages)

        return "MCP tool execution failed."

    @staticmethod
    def _extract_repository_data(
        result: Any,
    ) -> dict[str, Any]:
        """
        Extract JSON repository response from MCP.
        """

        if not result.content:

            raise RuntimeError(
                "MCP returned an empty response."
            )

        for item in result.content:

            text = getattr(
                item,
                "text",
                None,
            )

            if not text:
                continue

            try:

                data = json.loads(text)

            except json.JSONDecodeError:
                continue

            if isinstance(data, dict):
                return data

        raise RuntimeError(
            "MCP returned an invalid repository response."
        )