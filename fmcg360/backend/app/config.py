from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')
    database_url: str
    supabase_jwks_url: str
    supabase_issuer: str
    supabase_audience: str = 'authenticated'
    cors_origins: str = 'http://localhost:3000,http://localhost:5173'

settings = Settings()
