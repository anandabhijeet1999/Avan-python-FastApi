from fastapi import APIRouter, Query
from schemas.models import CreateIssueRequest, IssueResponse
from services.github_client import github_client

router = APIRouter(prefix="/api", tags=["Issues"])


@router.get("/list-issues", response_model=list[IssueResponse])
async def list_issues(
    owner: str = Query(..., description="Repository owner"),
    repo: str = Query(..., description="Repository name"),
):
    """List issues from a repository."""
    data = await github_client.list_issues(owner, repo)
    return [
        IssueResponse(
            number=i.get("number", 0),
            title=i.get("title", ""),
            body=i.get("body"),
            state=i.get("state", "open"),
            html_url=i.get("html_url", ""),
            created_at=i.get("created_at", ""),
        )
        for i in data
    ]


@router.post("/create-issue", response_model=IssueResponse)
async def create_issue(request: CreateIssueRequest):
    """Create an issue in a repository."""
    data = await github_client.create_issue(
        owner=request.owner,
        repo=request.repo,
        title=request.title,
        body=request.body,
    )
    return IssueResponse(
        number=data.get("number", 0),
        title=data.get("title", ""),
        body=data.get("body"),
        state=data.get("state", "open"),
        html_url=data.get("html_url", ""),
        created_at=data.get("created_at", ""),
    )
