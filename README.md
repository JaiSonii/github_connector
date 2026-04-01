# GitHub Cloud Connector

A high-performance, asynchronous REST API built with FastAPI that connects to GitHub using the OAuth 2.0 flow. This connector allows users to securely authenticate and perform actions like fetching repositories, viewing commits, and creating issues directly on their GitHub account.

## 🚀 Tech Stack
* **Backend Framework:** FastAPI / Python 3.12
* **External HTTP Client:** aiohttp (Fully asynchronous)
* **Configuration Management:** pydantic-settings
* **Logging:** loguru

## 🛠️ Prerequisites & Setup

To run this project locally, you must first register a new OAuth application on your GitHub account.

### Step 1: Create a GitHub OAuth App
1. Go to your GitHub **Settings** > **Developer settings** > **OAuth Apps**.
2. Click **New OAuth App**.
3. Fill in the following details:
   * **Application name:** `GitHub Connector Local` (or similar)
   * **Homepage URL:** `http://localhost:8000`
   * **Authorization callback URL:** `http://localhost:8000/login/callback`
4. Register the application and generate a **Client Secret**.

### Step 2: Configure Environment Variables
1. Clone this repository to your local machine.
2. In the root directory, create a `.env` file (ensure this file is in your `.gitignore`).
3. Add your OAuth credentials to the `.env` file:
   ```env
   GITHUB_CLIENT_ID=your_client_id_here
   GITHUB_CLIENT_SECRET=your_client_secret_here
   ```

### Step 3: Install Dependencies
Create a virtual environment and install the required packages:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
pip install -e .
```

## 🏃‍♂️ How to Run the Project

Start the application using Uvicorn:
```bash
python main.py
```
*The server will start at `http://127.0.0.1:8000`.*

## 📚 API Endpoints

### Authentication
* `GET /login/` - Redirects the user to GitHub to authorize the application.
* `GET /login/callback?code={code}` - Handles the GitHub redirect, exchanges the code for an access token, and returns the token.

### GitHub Actions
*Requires the token obtained from the login flow.*
* `GET /action/repos?token={token}` - Fetches all repositories for the authenticated user.
* `GET /action/issues?token={token}&owner={owner}&repo={repo}` - Lists issues for a specific repository.
* `POST /action/issues?token={token}` - Creates a new issue. Expects a JSON payload: `{"owner": "...", "repo": "...", "title": "...", "body": "..."}`
* `GET /action/commits?token={token}&owner={owner}&repo={repo}` - Fetches recent commits for a specific repository.