from fastapi import APIRouter, Query
from schemas.models import CommitResponse
from services.github_client import github_client

router = APIRouter(prefix="/api", tags=["Commits"])


@router.get("/commits", response_model=list[CommitResponse])
async def get_commits(
    owner: str = Query(..., description="Repository owner"),
    repo: str = Query(..., description="Repository name"),
):
    """Fetch commits from a repository."""
    data = await github_client.get_commits(owner, repo)
    return [
        CommitResponse(
            sha=c.get("sha", ""),
            message=c.get("commit", {}).get("message", ""),
            author_name=c.get("commit", {}).get("author", {}).get("name", "Unknown"),
            date=c.get("commit", {}).get("author", {}).get("date", ""),
            html_url=c.get("html_url", ""),
        )
        for c in data
    ]
