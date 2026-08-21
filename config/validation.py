"""
Configuration validation.
"""

from __future__ import annotations

from config.settings import (
    BACKEND_HOST,
    BACKEND_PORT,
    GEMINI_API_KEY,
    GEMINI_MODEL,
    GITHUB_REPO,
    GITHUB_TOKEN,
    GITHUB_OWNER,
)


def validate_configuration() -> None:
    """Validate required application configuration."""

    missing: list[str] = []

    if not GITHUB_TOKEN:
        missing.append("GITHUB_TOKEN")

    if not GITHUB_OWNER:
        missing.append("GITHUB_OWNER")

    if not GITHUB_REPO:
        missing.append("GITHUB_REPO")

    if not GEMINI_API_KEY:
        missing.append("GEMINI_API_KEY")

    if not GEMINI_MODEL:
        missing.append("GEMINI_MODEL")

    if not BACKEND_HOST:
        missing.append("BACKEND_HOST")

    if not BACKEND_PORT:
        missing.append("BACKEND_PORT")

    if missing:
        raise RuntimeError(
            "Missing required configuration values: "
            + ", ".join(missing)
        )