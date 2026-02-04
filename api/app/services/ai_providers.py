from typing import List, Tuple
import hashlib
import httpx

from api.app.config import settings


async def _post_json(url: str, payload: dict) -> dict:
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(url, json=payload)
        response.raise_for_status()
        return response.json()


def _fallback_embedding(image_bytes: bytes) -> List[float]:
    digest = hashlib.sha256(image_bytes).digest()
    return [b / 255 for b in digest[:32]]


async def estimate_depth(image_bytes: bytes) -> Tuple[str, dict]:
    if settings.depth_api_url:
        result = await _post_json(settings.depth_api_url, {"image": image_bytes.hex()})
        return result.get("depthMapUrl", ""), result
    return "", {"note": "depth estimation skipped (no provider configured)"}


async def segment_room(image_bytes: bytes) -> Tuple[str, dict]:
    if settings.segmentation_api_url:
        result = await _post_json(settings.segmentation_api_url, {"image": image_bytes.hex()})
        return result.get("segmentationUrl", ""), result
    return "", {"note": "segmentation skipped (no provider configured)"}


async def embed_style(image_bytes: bytes) -> List[float]:
    if settings.clip_api_url:
        result = await _post_json(settings.clip_api_url, {"image": image_bytes.hex()})
        return result.get("embedding", [])
    return _fallback_embedding(image_bytes)


async def analyze_style_and_layout(image_bytes: bytes) -> Tuple[List[str], str]:
    if settings.llm_api_url:
        result = await _post_json(settings.llm_api_url, {"image": image_bytes.hex()})
        return result.get("styleTags", []), result.get("notes", "")
    return ["modern", "neutral"], "LLM analysis skipped; using fallback style tags."
