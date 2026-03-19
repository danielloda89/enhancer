from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path


class Settings(BaseSettings):
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_SERVER: str
    POSTGRES_DB: str

    model_config = SettingsConfigDict(env_file=".env")
    print(model_config)

    @property
    def db_url(self):
        url = (
            f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_SERVER}/{self.POSTGRES_DB}"
        )
        return url


print("=== CONFIG ===")
print(Settings.model_config)
print("\n=== ENV FILE ===")
print("Path:", Path.cwd() / ".env")
print("Exists:", (Path.cwd() / ".env").exists())
print("\n=== ENV CONTENTS ===")
if (Path.cwd() / ".env").exists():
    with open(".env") as f:
        print(f.read())
