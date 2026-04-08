from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent


class ApiSettings(BaseSettings):
    usda_ams_api_key: str = Field(alias="USDA_AMS_API_KEY")

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        case_sensitive=False,
        extra="ignore",
        populate_by_name=True,
    )

api_settings = ApiSettings()
