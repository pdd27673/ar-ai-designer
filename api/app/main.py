import hashlib
import time
import logging
from typing import Optional
from fastapi import FastAPI, UploadFile, File, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from api.app.config import settings
from api.app.models.schemas import AnalyzeRoomResponse, RoomAnalysis, Dimensions, RecommendationsResponse, AssetResponse
from api.app.services.ai_providers import analyze_style_and_layout, embed_style, estimate_depth, segment_room
from api.app.services.recommendation import build_recommendations
from api.app.services.store import store
from api.app.services.catalog import load_catalog
from api.app.utils.cache import TTLCache
from api.app.utils.logging import setup_logging, get_logger
from api.app.middleware import RateLimitMiddleware

# Setup logging
setup_logging()
logger = get_logger(__name__)

app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description="AI-powered interior design with room analysis and furniture recommendations"
)
cache = TTLCache(settings.cache_ttl_seconds)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(RateLimitMiddleware, max_requests=100, window_seconds=60)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()
    try:
        response = await call_next(request)
        duration_ms = int((time.time() - start) * 1000)
        response.headers["X-Response-Time"] = f"{duration_ms}ms"
        
        logger.info(
            f"{request.method} {request.url.path} - {response.status_code} - {duration_ms}ms"
        )
        return response
    except Exception as e:
        logger.error(f"Request failed: {request.method} {request.url.path} - {str(e)}")
        raise


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    logger.warning(f"HTTP {exc.status_code}: {exc.detail} - {request.url.path}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )


@app.post("/analyze-room", response_model=AnalyzeRoomResponse)
async def analyze_room(room_name: Optional[str] = None, image: UploadFile = File(...)) -> AnalyzeRoomResponse:
    """
    Analyze a room photo and return style tags, dimensions, and recommendations.
    
    - **room_name**: Optional name for the room
    - **image**: Room photo (JPEG or PNG)
    """
    if not image.content_type or not image.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    image_bytes = await image.read()
    
    # Validate file size (max 10MB)
    if len(image_bytes) > 10 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="Image too large (max 10MB)")
    
    image_hash = hashlib.sha256(image_bytes).hexdigest()

    cached = cache.get(image_hash)
    if cached:
        logger.info(f"Cache hit for image hash {image_hash[:8]}")
        return AnalyzeRoomResponse(analysis=cached)

    logger.info(f"Analyzing new room image (hash: {image_hash[:8]})")
    
    try:
        style_tags, notes = await analyze_style_and_layout(image_bytes)
        style_embedding = await embed_style(image_bytes)
        await estimate_depth(image_bytes)
        await segment_room(image_bytes)
    except Exception as e:
        logger.error(f"AI analysis failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to analyze room")

    analysis = RoomAnalysis(
        id=store.new_analysis_id(),
        roomName=room_name,
        imageUrl=None,
        imageHash=image_hash,
        styleTags=style_tags,
        styleEmbedding=style_embedding,
        dimensions=Dimensions(widthCm=450, depthCm=350, heightCm=250),
        notes=notes,
        createdAt=store.now_iso(),
    )
    store.save_analysis(analysis)
    cache.set(image_hash, analysis)
    
    logger.info(f"Room analysis complete: {analysis.id}")
    return AnalyzeRoomResponse(analysis=analysis)


@app.get("/recommendations", response_model=RecommendationsResponse)
async def get_recommendations(analysis_id: str, limit: int = 8) -> RecommendationsResponse:
    """
    Get furniture recommendations for an analyzed room.
    
    - **analysis_id**: ID from the analyze-room endpoint
    - **limit**: Max number of recommendations (default 8)
    """
    if limit < 1 or limit > 50:
        raise HTTPException(status_code=400, detail="Limit must be between 1 and 50")
    
    analysis = store.get_analysis(analysis_id)
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    logger.info(f"Generating {limit} recommendations for analysis {analysis_id}")
    recommendations = build_recommendations(analysis, limit=limit)
    
    return RecommendationsResponse(analysisId=analysis_id, recommendations=recommendations)


@app.get("/assets", response_model=AssetResponse)
async def get_assets(item_id: str) -> AssetResponse:
    """
    Get detailed asset information for a furniture item.
    
    - **item_id**: Furniture item ID
    """
    items, links = load_catalog()
    item = next((entry for entry in items if entry.id == item_id), None)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    product_links = [link for link in links if link.furnitureItemId == item_id]
    return AssetResponse(item=item, productLinks=product_links)


@app.get("/health")
async def health_check() -> dict:
    """Health check endpoint for monitoring."""
    return {
        "status": "ok",
        "version": settings.api_version,
        "cache_size": len(cache._store)
    }


@app.on_event("startup")
async def startup_event():
    logger.info(f"Starting {settings.api_title} v{settings.api_version}")
    # Preload catalog to validate JSON
    try:
        items, links = load_catalog()
        logger.info(f"Loaded catalog: {len(items)} items, {len(links)} product links")
    except Exception as e:
        logger.error(f"Failed to load catalog: {str(e)}")


@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down API server")
