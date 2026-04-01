import pytest
import os
from fastapi.testclient import TestClient
from src.main import create_app

app = create_app()

@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c

# Check if a real token exists in the environment variables
REAL_GITHUB_TOKEN = os.getenv("GITHUB_TEST_TOKEN")

# Skip these tests entirely if the token isn't provided
@pytest.mark.skipif(not REAL_GITHUB_TOKEN, reason="No GITHUB_TEST_TOKEN found in environment.")
class TestLiveGitHubIntegration:

    def test_live_get_repos(self, client):
        """Actually hits the GitHub API to fetch real repositories."""
        response = client.get(f"/action/repos?token={REAL_GITHUB_TOKEN}")
        
        assert response.status_code == 200
        data = response.json()
        
        # We don't know exactly what repos you have, but it should be a list!
        assert isinstance(data, list)
        if len(data) > 0:
            assert "name" in data[0]
            assert "html_url" in data[0]

    def test_live_get_issues_bad_repo(self, client):
        """Tests live GitHub response when asking for a repo that doesn't exist."""
        # Using a gibberish repo name
        owner = "torvalds"
        repo = "this-repo-definitely-does-not-exist-12345"
        
        response = client.get(
            f"/action/issues?token={REAL_GITHUB_TOKEN}&owner={owner}&repo={repo}"
        )
        
        # GitHub should return a 404 Not Found, and your API should bubble that up 
        # (or handle it gracefully, depending on how you programmed your connector exception block)
        assert response.status_code in [404, 500]