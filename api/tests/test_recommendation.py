from api.app.models.schemas import RoomAnalysis, Dimensions
from api.app.services.recommendation import build_recommendations


def test_build_recommendations():
    analysis = RoomAnalysis(
        id="test-id",
        imageHash="test-hash",
        styleTags=["modern", "neutral"],
        dimensions=Dimensions(widthCm=450, depthCm=350, heightCm=250),
        notes="Test room",
        createdAt="2024-01-01T00:00:00Z"
    )
    
    recommendations = build_recommendations(analysis, limit=4)
    
    assert len(recommendations) <= 4
    assert all(hasattr(rec, "item") for rec in recommendations)
    assert all(hasattr(rec, "score") for rec in recommendations)
    assert all(hasattr(rec, "reason") for rec in recommendations)
