from typing import List

from api.app.models.schemas import RoomAnalysis, Recommendation, FurnitureItem, ProductLink
from api.app.services.catalog import load_catalog


def _score_item(analysis: RoomAnalysis, item: FurnitureItem) -> float:
    style_overlap = len(set(analysis.styleTags) & set(item.styleTags))
    size_fit = 0
    if item.dimensions.widthCm <= analysis.dimensions.widthCm:
        size_fit += 0.5
    if item.dimensions.depthCm <= analysis.dimensions.depthCm:
        size_fit += 0.5
    return style_overlap + size_fit


def build_recommendations(analysis: RoomAnalysis, limit: int = 8) -> List[Recommendation]:
    items, links = load_catalog()
    link_map = {}
    for link in links:
        link_map.setdefault(link.furnitureItemId, []).append(link)

    scored = []
    for item in items:
        score = _score_item(analysis, item)
        reason = "Matched style tags and fits approximate room dimensions."
        scored.append((score, item, reason))

    scored.sort(key=lambda row: row[0], reverse=True)
    recommendations = []
    for score, item, reason in scored[:limit]:
        recommendations.append(
            Recommendation(
                item=item,
                score=score,
                reason=reason,
                productLinks=link_map.get(item.id, []),
            )
        )
    return recommendations
