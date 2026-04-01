from fastapi import APIRouter
from fastapi.responses import RedirectResponse
from fastapi.exceptions import HTTPException
from src.config import settings
from src.connector import connector
from loguru import logger

router = APIRouter(prefix="/login", tags=["login"])

@router.get("/")
async def login():
    logger.info("Redirecting to GitHub for login.")
    return RedirectResponse(settings.github_redirect_uri.format(GITHUB_CLIENT_ID=settings.github_client_id))

@router.get("/callback")
async def callback(code: str):
    if not code:
        logger.warning("Callback received without a code.")
        raise HTTPException(status_code=400, detail="Code is required")
    try:
        logger.info("Exchanging code for access token.")
        token = await connector.get_token(code)
        if not token:
            logger.error("Failed to retrieve access token from GitHub.")
            raise HTTPException(status_code=500, detail="Could not retrieve access token.")
        logger.info("Login successful.")
        return {"message": "Login successful!", "token": token}
    except Exception as e:
        logger.error(f"Error in /login/callback endpoint: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")