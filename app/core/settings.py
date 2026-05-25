from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Application Info
    app_name: str = "Simple AI Agents Boilerplate"
    version: str = "0.1.0"

    # Provider APIs
    openrouter_api_key: str | None = None
    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    openai_api_key: str | None = None
    openai_base_url: str = "https://api.openai.com/v1"
    
    # Search Tools
    tavily_api_key: str | None = None

    # Database configuration (if needed in the future)
    db_url: str = "sqlite:///dev.db"
    
    # LLM Models
    model: str
    
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    
settings = Settings() # type: ignore
