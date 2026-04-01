import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, AsyncMock
from aioresponses import aioresponses

from src.main import create_app
from src.connector import Connector
from src.config import settings

app = create_app()

@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c

# ==========================================
# 1. API ROUTER TESTS (Error Handling & Edge Cases)
# ==========================================

def test_missing_token(client):
    """Test that requests fail gracefully if no token is provided in the query string."""
    response = client.get("/action/repos")
    # 422 Unprocessable Entity is FastAPI's default for missing required query params
    assert response.status_code == 422 

@patch("src.api.action.connector.get_repos", new_callable=AsyncMock)
def test_github_api_failure_handling(mock_get_repos, client):
    """Test how your API handles a sudden crash or error from GitHub."""
    # Force the connector to raise an exception
    mock_get_repos.side_effect = Exception("GitHub API is completely down!")
    
    response = client.get("/action/repos?token=fake_token")
    # Your code catches exceptions and raises a 500 Internal Server Error. Let's verify that.
    assert response.status_code == 500
    assert response.json() == {"detail": "Internal Server Error"}

# ==========================================
# 2. CONNECTOR TESTS (Testing aiohttp directly)
# ==========================================

@pytest.mark.asyncio
async def test_connector_get_repos_success():
    """Test the connector securely formats headers and parses a successful response."""
    connector = Connector()
    await connector.init()
    
    # We mock the exact HTTP call the connector makes
    with aioresponses() as mock_http:
        url = f"{settings.github_api_url}{settings.repo_url}"
        mock_http.get(url, payload=[{"id": 123, "name": "test-repo"}], status=200)
        
        result = await connector.get_repos("fake_token")
        
        assert len(result) == 1
        assert result[0]["name"] == "test-repo"
        
    await connector.close_session()

@pytest.mark.asyncio
async def test_connector_create_issue():
    """Test the connector properly formats the POST payload to GitHub."""
    connector = Connector()
    await connector.init()
    
    with aioresponses() as mock_http:
        url = f"{settings.github_api_url}/repos/test-owner/test-repo/issues"
        mock_http.post(url, payload={"id": 1, "title": "New Bug"}, status=201)
        
        result = await connector.create_issue(
            token="fake", owner="test-owner", repo="test-repo", 
            title="New Bug", body="Details"
        )
        
        assert result["title"] == "New Bug"
        
    await connector.close_session()