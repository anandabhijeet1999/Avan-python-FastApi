import httpx
from fastapi import HTTPException

from config import settings


class GitHubClient:
    BASE_URL = "https://api.github.com"

    def __init__(self):
        self.headers: dict[str, str] = {
            "Accept": "application/vnd.github+json",
        }
        if settings.GITHUB_PAT:
            self.headers["Authorization"] = f"token {settings.GITHUB_PAT}"

    @staticmethod
    def _require_pat() -> None:
        if not settings.GITHUB_PAT:
            raise HTTPException(
                status_code=503,
                detail="GITHUB_PAT is not set. Add your token to a .env file (GITHUB_PAT=...).",
            )

    def _client(self) -> httpx.AsyncClient:
        return httpx.AsyncClient(
            base_url=self.BASE_URL,
            headers=self.headers,
            timeout=30.0,
        )

    async def get_repos(self) -> list[dict]:
        self._require_pat()
        async with self._client() as client:
            response = await client.get("/user/repos", params={"per_page": 100, "sort": "updated"})
            response.raise_for_status()
            return response.json()

    async def create_issue(self, owner: str, repo: str, title: str, body: str = "") -> dict:
        self._require_pat()
        async with self._client() as client:
            response = await client.post(
                f"/repos/{owner}/{repo}/issues",
                json={"title": title, "body": body},
            )
            response.raise_for_status()
            return response.json()

    async def list_issues(self, owner: str, repo: str) -> list[dict]:
        async with self._client() as client:
            response = await client.get(
                f"/repos/{owner}/{repo}/issues",
                params={"state": "all", "per_page": 50},
            )
            response.raise_for_status()
            return response.json()

    async def create_pull_request(
        self, owner: str, repo: str, title: str, body: str, head: str, base: str
    ) -> dict:
        self._require_pat()
        async with self._client() as client:
            response = await client.post(
                f"/repos/{owner}/{repo}/pulls",
                json={"title": title, "body": body, "head": head, "base": base},
            )
            response.raise_for_status()
            return response.json()

    async def get_commits(self, owner: str, repo: str) -> list[dict]:
        async with self._client() as client:
            response = await client.get(
                f"/repos/{owner}/{repo}/commits",
                params={"per_page": 50},
            )
            response.raise_for_status()
            return response.json()


github_client = GitHubClient()
