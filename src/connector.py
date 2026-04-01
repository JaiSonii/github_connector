from aiohttp import ClientSession, ClientResponseError
from src.config import settings
from typing import Optional, Dict, Any, List
from loguru import logger

class Connector:
    def __init__(self) -> None:
        self._login_session: Optional[ClientSession] = None
        self._api_session: Optional[ClientSession] = None

    async def init(self):
        if not self._login_session:
            self._login_session = ClientSession(base_url=settings.github_base_url)
            logger.info("Login session initialized.")
        if not self._api_session:
            self._api_session = ClientSession(base_url=settings.github_api_url)
            logger.info("API session initialized.")

    async def get_token(self, code: str):
        try:
            if not self._login_session:
                await self.init()
            assert self._login_session is not None
            payload = {
                "client_id": settings.github_client_id,
                "client_secret": settings.github_client_secret,
                "code": code
            }
            headers = {"Accept": "application/json"}
            async with self._login_session.post(settings.token_url, json=payload, headers=headers) as res:
                res.raise_for_status()
                data = await res.json()
                access_token = data.get("access_token")
                if access_token:
                    logger.info("Successfully retrieved access token.")
                else:
                    logger.warning("Access token not found in response.")
                return access_token
        except ClientResponseError as e:
            logger.error(f"Error getting token: {e.status} {e.message}")
            raise
        except Exception as e:
            logger.error(f"An unexpected error occurred while getting token: {e}")
            raise

    async def get_repos(self, token: str):
        try:
            if not self._api_session:
                await self.init()
            assert self._api_session is not None
            headers = {
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github.v3+json"
            }
            async with self._api_session.get(settings.repo_url, headers=headers) as res:
                res.raise_for_status()
                logger.info("Successfully retrieved repositories.")
                return await res.json()
        except ClientResponseError as e:
            logger.error(f"Error getting repos: {e.status} {e.message}")
            raise
        except Exception as e:
            logger.error(f"An unexpected error occurred while getting repos: {e}")
            raise
    
    async def create_issue(self, token: str, owner: str, repo: str, title: str, body: str) -> Dict[str, Any]:
        try:
            if not self._api_session:
                await self.init()
            assert self._api_session is not None
            headers = {
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github.v3+json"
            }
            payload = {"title": title, "body": body}
            url = f"/repos/{owner}/{repo}/issues"
            async with self._api_session.post(url, json=payload, headers=headers) as res:
                res.raise_for_status()
                logger.info(f"Successfully created issue in {owner}/{repo}")
                return await res.json()
        except ClientResponseError as e:
            logger.error(f"Error creating issue: {e.status} {e.message}")
            raise
        except Exception as e:
            logger.error(f"An unexpected error occurred while creating issue: {e}")
            raise

    async def get_issues(self, token: str, owner: str, repo: str) -> List[Dict[str, Any]]:
        try:
            if not self._api_session:
                await self.init()
            assert self._api_session is not None
            headers = {
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github.v3+json"
            }
            url = f"/repos/{owner}/{repo}/issues"
            async with self._api_session.get(url, headers=headers) as res:
                res.raise_for_status()
                logger.info(f"Successfully retrieved issues from {owner}/{repo}")
                return await res.json()
        except ClientResponseError as e:
            logger.error(f"Error getting issues: {e.status} {e.message}")
            raise
        except Exception as e:
            logger.error(f"An unexpected error occurred while getting issues: {e}")
            raise

    async def get_commits(self, token: str, owner: str, repo: str) -> List[Dict[str, Any]]:
        try:
            if not self._api_session:
                await self.init()
            assert self._api_session is not None
            headers = {
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github.v3+json"
            }
            url = f"/repos/{owner}/{repo}/commits"
            async with self._api_session.get(url, headers=headers) as res:
                res.raise_for_status()
                logger.info(f"Successfully retrieved commits from {owner}/{repo}")
                return await res.json()
        except ClientResponseError as e:
            logger.error(f"Error getting commits: {e.status} {e.message}")
            raise
        except Exception as e:
            logger.error(f"An unexpected error occurred while getting commits: {e}")
            raise

    async def close_session(self):
        if self._login_session and not self._login_session.closed:
            await self._login_session.close()
            logger.info("Login session closed.")
        if self._api_session and not self._api_session.closed:
            await self._api_session.close()
            logger.info("API session closed.")

connector = Connector()
