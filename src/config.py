from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    github_client_id: str
    github_client_secret: str
    
    github_redirect_uri: str = "https://github.com/login/oauth/authorize?client_id={GITHUB_CLIENT_ID}&scope=repo"
    github_base_url: str = "https://github.com"
    token_url: str = "login/oauth/access_token"
    github_api_url: str = "https://api.github.com"
    repo_url: str = "/user/repos"
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings() #type: ignore