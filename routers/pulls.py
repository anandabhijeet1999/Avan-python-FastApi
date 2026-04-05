from fastapi import APIRouter
from schemas.models import CreatePRRequest, PRResponse
from services.github_client import github_client

router = APIRouter(prefix="/api", tags=["Pull Requests"])


@router.post("/create-pr", response_model=PRResponse)
async def create_pull_request(request: CreatePRRequest):
    """Create a pull request in a repository."""
    data = await github_client.create_pull_request(
        owner=request.owner,
        repo=request.repo,
        title=request.title,
        body=request.body,
        head=request.head,
        base=request.base,
    )
    return PRResponse(
        number=data.get("number", 0),
        title=data.get("title", ""),
        html_url=data.get("html_url", ""),
        state=data.get("state", "open"),
        created_at=data.get("created_at", ""),
    )
