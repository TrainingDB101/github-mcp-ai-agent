"""
Development launcher for the GitHub MCP AI Agent.

Starts FastAPI and automatically opens the browser.
"""

from __future__ import annotations

import threading
import time
import webbrowser

import uvicorn


HOST = "127.0.0.1"
PORT = 8000


def open_browser() -> None:
    """
    Open the application in the default browser.
    """

    time.sleep(1.5)

    webbrowser.open(
        f"http://{HOST}:{PORT}"
    )


def main() -> None:
    """
    Start the development server.
    """

    print("=" * 60)
    print("GitHub MCP AI Agent")
    print("=" * 60)

    print()
    print(
        f"Starting server at http://{HOST}:{PORT}"
    )

    print(
        "Browser will open automatically..."
    )

    browser_thread = threading.Thread(
        target=open_browser,
        daemon=True,
    )

    browser_thread.start()

    uvicorn.run(
        "backend.api:app",
        host=HOST,
        port=PORT,
        reload=False,
    )


if __name__ == "__main__":
    main()