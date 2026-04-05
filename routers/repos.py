from fastapi import APIRouter
from schemas.models import RepoResponse
from services.github_client import github_client

router = APIRouter(prefix="/api", tags=["Repositories"])


@router.get("/repos", response_model=list[RepoResponse])
async def get_repos():
    """Fetch repositories for the authenticated user."""
    data = await github_client.get_repos()
    return [
        RepoResponse(
            name=r.get("name", ""),
            full_name=r.get("full_name", ""),
            description=r.get("description"),
            html_url=r.get("html_url", ""),
            language=r.get("language"),
            stargazers_count=r.get("stargazers_count", 0),
            updated_at=r.get("updated_at", ""),
        )
        for r in data
    ]
