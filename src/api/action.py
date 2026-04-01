from fastapi import APIRouter
from fastapi.exceptions import HTTPException
from src.connector import connector
from loguru import logger
from pydantic import BaseModel
from typing import List, Dict, Any

router = APIRouter(prefix="/action", tags=["actions"])

class IssueCreate(BaseModel):
    owner: str
    repo: str
    title: str
    body: str

@router.get("/repos")
async def repos(token: str):
    if not token:
        raise HTTPException(status_code=400, detail="Token is required")
    try:
        repos = await connector.get_repos(token)
        return repos
    except Exception as e:
        logger.error(f"Error in /repos endpoint: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")

@router.post("/issues", response_model=Dict[str, Any])
async def create_issue(token: str, issue: IssueCreate):
    if not token:
        raise HTTPException(status_code=400, detail="Token is required")
    try:
        created_issue = await connector.create_issue(
            token=token,
            owner=issue.owner,
            repo=issue.repo,
            title=issue.title,
            body=issue.body
        )
        return created_issue
    except Exception as e:
        logger.error(f"Error in /issues (POST) endpoint: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")

@router.get("/issues", response_model=List[Dict[str, Any]])
async def get_issues(token: str, owner: str, repo: str):
    if not token:
        raise HTTPException(status_code=400, detail="Token is required")
    try:
        issues = await connector.get_issues(token=token, owner=owner, repo=repo)
        return issues
    except Exception as e:
        logger.error(f"Error in /issues (GET) endpoint: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")

@router.get("/commits", response_model=List[Dict[str, Any]])
async def get_commits(token: str, owner: str, repo: str):
    if not token:
        raise HTTPException(status_code=400, detail="Token is required")
    try:
        commits = await connector.get_commits(token=token, owner=owner, repo=repo)
        return commits
    except Exception as e:
        logger.error(f"Error in /commits (GET) endpoint: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")