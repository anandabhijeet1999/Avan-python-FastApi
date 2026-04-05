from pydantic import BaseModel
from typing import Optional


class CreateIssueRequest(BaseModel):
    owner: str
    repo: str
    title: str
    body: str = ""


class CreatePRRequest(BaseModel):
    owner: str
    repo: str
    title: str
    body: str = ""
    head: str
    base: str


class RepoResponse(BaseModel):
    name: str
    full_name: str
    description: Optional[str] = None
    html_url: str
    language: Optional[str] = None
    stargazers_count: int = 0
    updated_at: str


class IssueResponse(BaseModel):
    number: int
    title: str
    body: Optional[str] = None
    state: str
    html_url: str
    created_at: str


class CommitResponse(BaseModel):
    sha: str
    message: str
    author_name: str
    date: str
    html_url: str


class PRResponse(BaseModel):
    number: int
    title: str
    html_url: str
    state: str
    created_at: str
