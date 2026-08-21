"""
Configuration check.
"""

from config.settings import (
    BACKEND_HOST,
    BACKEND_PORT,
    GEMINI_API_KEY,
    GEMINI_MODEL,
    GITHUB_OWNER,
    GITHUB_REPO,
    GITHUB_TOKEN,
)


def main() -> None:
    """Display configuration status."""

    print("=" * 60)
    print("Configuration Check")
    print("=" * 60)

    print(
        f"GITHUB_TOKEN: "
        f"{'Configured' if GITHUB_TOKEN else 'MISSING'}"
    )

    print(f"GITHUB_OWNER: {GITHUB_OWNER}")
    print(f"GITHUB_REPO: {GITHUB_REPO}")

    print(
        f"GEMINI_API_KEY: "
        f"{'Configured' if GEMINI_API_KEY else 'MISSING'}"
    )

    print(f"GEMINI_MODEL: {GEMINI_MODEL}")

    print(f"BACKEND_HOST: {BACKEND_HOST}")
    print(f"BACKEND_PORT: {BACKEND_PORT}")

    print("=" * 60)


if __name__ == "__main__":
    main()