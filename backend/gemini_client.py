"""
Gemini client for the GitHub MCP AI Agent.
"""

from __future__ import annotations

import os

from dotenv import load_dotenv
from google import genai


load_dotenv()


class GeminiClient:
    """
    Wrapper around Google's Gemini API.
    """

    def __init__(self) -> None:

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise RuntimeError(
                "GEMINI_API_KEY is not configured."
            )

        self.client = genai.Client(
            api_key=api_key,
        )

        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-3.6-flash",
        )

    def generate(
        self,
        prompt: str,
    ) -> str:
        """
        Generate a text response from Gemini.
        """

        if not prompt.strip():
            raise ValueError(
                "Prompt cannot be empty."
            )

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )

        text = getattr(
            response,
            "text",
            None,
        )

        if not text:
            raise RuntimeError(
                "Gemini returned an empty response."
            )

        return text.strip()