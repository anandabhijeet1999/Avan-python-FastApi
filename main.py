import httpx
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import repos, issues, pulls, commits
from utils.exceptions import github_exception_handler

app = FastAPI(
    title="GitHub Cloud Connector",
    description="A REST API connector for GitHub that supports repos, issues, commits, and pull requests.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(httpx.HTTPStatusError, github_exception_handler)

app.include_router(repos.router)
app.include_router(issues.router)
app.include_router(pulls.router)
app.include_router(commits.router)


@app.get("/", tags=["Health"])
async def health_check():
    return {"status": "ok", "service": "GitHub Cloud Connector"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
