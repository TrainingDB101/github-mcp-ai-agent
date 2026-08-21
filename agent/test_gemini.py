"""
Test Gemini connectivity.
"""

from __future__ import annotations

from agent.gemini_client import GeminiClient
from prompts.system_prompt import SYSTEM_PROMPT


def main() -> None:

    print("=" * 70)
    print("Gemini Connectivity Test")
    print("=" * 70)

    print()
    print("Creating Gemini client...")

    client = GeminiClient()

    print("Gemini client created.")
    print()

    print("Sending test request...")

    response = client.generate(
        prompt="Respond with exactly: Gemini connection successful.",
        system_instruction=SYSTEM_PROMPT,
    )

    print()
    print("Gemini response:")
    print("-" * 70)
    print(response)
    print("-" * 70)

    print()
    print("Gemini connectivity test completed successfully.")


if __name__ == "__main__":
    main()