from pydantic import BaseModel
import os


class Settings(BaseModel):
    api_title: str = "AI Interior Design API"
    api_version: str = "0.1.0"

    depth_api_url: str = os.getenv("DEPTH_API_URL", "")
    segmentation_api_url: str = os.getenv("SEGMENTATION_API_URL", "")
    clip_api_url: str = os.getenv("CLIP_API_URL", "")
    llm_api_url: str = os.getenv("LLM_API_URL", "")

    storage_base_url: str = os.getenv("STORAGE_BASE_URL", "")
    catalog_path: str = os.getenv(
        "CATALOG_PATH", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "data", "seed_catalog.json"))
    )

    cache_ttl_seconds: int = int(os.getenv("CACHE_TTL_SECONDS", "900"))


settings = Settings()
