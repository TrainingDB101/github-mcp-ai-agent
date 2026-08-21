"""
Application configuration.

Loads configuration values from environment variables.
"""

from __future__ import annotations

import os

from dotenv import load_dotenv


load_dotenv()


# ============================================================================
# GITHUB
# ============================================================================

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()

GITHUB_OWNER = os.getenv(
    "GITHUB_OWNER",
    "TrainingDB101",
).strip()

GITHUB_REPO = os.getenv(
    "GITHUB_REPO",
    "shopsphere-databricks-training",
).strip()


# ============================================================================
# GEMINI
# ============================================================================

GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY",
    "",
).strip()

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.6-flash",
).strip()


# ============================================================================
# BACKEND
# ============================================================================

BACKEND_HOST = os.getenv(
    "BACKEND_HOST",
    "127.0.0.1",
).strip()

BACKEND_PORT = int(
    os.getenv(
        "BACKEND_PORT",
        "8000",
    )
)


# ============================================================================
# APPLICATION
# ============================================================================

APP_NAME = os.getenv(
    "APP_NAME",
    "GitHub MCP AI Agent",
).strip()

LOG_LEVEL = os.getenv(
    "LOG_LEVEL",
    "INFO",
).strip().upper()