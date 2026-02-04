from typing import List, Optional
from pydantic import BaseModel, Field


class Dimensions(BaseModel):
    widthCm: float = Field(..., ge=0)
    depthCm: float = Field(..., ge=0)
    heightCm: float = Field(..., ge=0)


class RoomAnalysis(BaseModel):
    id: str
    roomName: Optional[str] = None
    imageUrl: Optional[str] = None
    imageHash: str
    styleTags: List[str]
    styleEmbedding: Optional[List[float]] = None
    dimensions: Dimensions
    notes: str
    createdAt: str


class AnalyzeRoomResponse(BaseModel):
    analysis: RoomAnalysis


class FurnitureItem(BaseModel):
    id: str
    name: str
    category: str
    dimensions: Dimensions
    styleTags: List[str]
    modelUrl: str
    thumbnailUrl: Optional[str] = None


class ProductLink(BaseModel):
    id: str
    furnitureItemId: str
    retailer: str
    url: str
    price: Optional[str] = None


class Recommendation(BaseModel):
    item: FurnitureItem
    score: float
    reason: str
    productLinks: List[ProductLink]


class RecommendationsResponse(BaseModel):
    analysisId: str
    recommendations: List[Recommendation]


class AssetResponse(BaseModel):
    item: FurnitureItem
    productLinks: List[ProductLink]
