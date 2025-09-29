from pydantic import BaseSettings, AnyHttpUrl

class Settings(BaseSettings):
    API_BASE_URL: AnyHttpUrl
    API_KEY: str
    CACHE_TTL_SECONDS: int = 300

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
