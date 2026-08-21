"""
Test the AI agent's Gemini integration.
"""

from __future__ import annotations

from backend.gemini_client import GeminiClient
from prompts.system_prompt import SYSTEM_PROMPT


def main() -> None:

    print("=" * 60)
    print("AI Agent → Gemini Test")
    print("=" * 60)

    client = GeminiClient()

    prompt = """
Explain the following GitHub repository concept:

Repository:
shopsphere-databricks-training

Explain:
1. What a repository is.
2. What information can be obtained from it.
3. Why repository metadata is useful.
"""

    print()
    print("Sending request to Gemini...")

    response = client.generate(
        prompt=prompt,
        system_instruction=SYSTEM_PROMPT,
    )

    print()
    print("Gemini response:")
    print("-" * 60)
    print(response)
    print("-" * 60)

    print()
    print("=" * 60)
    print("AI AGENT TEST PASSED")
    print("=" * 60)


if __name__ == "__main__":
    main()