"""
Test Gemini API connectivity.
"""

from __future__ import annotations

from backend.gemini_client import GeminiClient


def main() -> None:

    print("=" * 60)
    print("Gemini API Connection Test")
    print("=" * 60)

    print()
    print("Connecting to Gemini...")

    client = GeminiClient()

    response = client.generate(
        prompt=(
            "Explain in one sentence what a GitHub repository is."
        )
    )

    print()
    print("Gemini response:")
    print(response)

    print()
    print("=" * 60)
    print("GEMINI TEST PASSED")
    print("=" * 60)


if __name__ == "__main__":
    main()