"""
FastAPI backend for the GitHub MCP AI Agent.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from agent.agent import run_agent


BASE_DIR = Path(__file__).resolve().parent.parent

FRONTEND_DIR = BASE_DIR / "frontend"


app = FastAPI(
    title="GitHub MCP AI Agent",
    description="AI-powered GitHub repository assistant using MCP.",
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:8000",
        "http://localhost:8000",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


class ConversationMessage(BaseModel):
    role: str
    content: str


class AgentRequest(BaseModel):

    owner: str = Field(
        ...,
        min_length=1,
    )

    repo: str = Field(
        ...,
        min_length=1,
    )

    query: str = Field(
        ...,
        min_length=1,
    )

    history: list[ConversationMessage] = Field(
        default_factory=list
    )


class AgentResponse(BaseModel):

    success: bool

    response: str

    owner: str

    repo: str

    execution_steps: list[dict[str, Any]]

    repository_data: dict[str, Any] = Field(
        default_factory=dict
    )


@app.get("/api/health")
async def health_check() -> dict[str, str]:

    return {
        "status": "ok",
        "service": "GitHub MCP AI Agent",
    }


@app.post(
    "/api/ask",
    response_model=AgentResponse,
)
async def ask_agent(
    request: AgentRequest,
) -> AgentResponse:

    owner = request.owner.strip()
    repo = request.repo.strip()
    query = request.query.strip()

    if not owner:

        raise HTTPException(
            status_code=400,
            detail="GitHub repository owner is required.",
        )

    if not repo:

        raise HTTPException(
            status_code=400,
            detail="GitHub repository name is required.",
        )

    if not query:

        raise HTTPException(
            status_code=400,
            detail="Query is required.",
        )

    history = [
        {
            "role": message.role,
            "content": message.content,
        }
        for message in request.history[-10:]
    ]

    try:

        result = await run_agent(
            query=query,
            owner=owner,
            repo=repo,
            history=history,
        )

        return AgentResponse(
            success=True,
            response=str(
                result.get(
                    "response",
                    "No response returned.",
                )
            ),
            owner=owner,
            repo=repo,
            execution_steps=result.get(
                "execution_steps",
                [],
            ),
            repository_data=result.get(
                "repository_data",
                {},
            ),
        )

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=f"Agent execution failed: {exc}",
        ) from exc


if FRONTEND_DIR.exists():

    app.mount(
        "/",
        StaticFiles(
            directory=str(FRONTEND_DIR),
            html=True,
        ),
        name="frontend",
    )


if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        "backend.api:app",
        host="127.0.0.1",
        port=8000,
        reload=False,
    )