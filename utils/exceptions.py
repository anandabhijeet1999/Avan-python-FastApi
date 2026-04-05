from fastapi import Request
from fastapi.responses import JSONResponse
import httpx


async def github_exception_handler(request: Request, exc: httpx.HTTPStatusError):
    status_code = exc.response.status_code
    detail = "GitHub API error"

    if status_code == 401:
        detail = "Invalid or expired GitHub token. Please check your PAT."
    elif status_code == 403:
        detail = "Access forbidden. You may have hit the rate limit or lack permissions."
    elif status_code == 404:
        detail = "Resource not found. Check the owner/repo name."
    elif status_code == 422:
        detail = "Validation failed. Check your request parameters."
    else:
        try:
            body = exc.response.json()
            detail = body.get("message", detail)
        except Exception:
            pass

    return JSONResponse(
        status_code=status_code,
        content={"detail": detail},
    )
