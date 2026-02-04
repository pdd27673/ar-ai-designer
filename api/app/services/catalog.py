import json
from typing import List, Tuple

from api.app.config import settings
from api.app.models.schemas import FurnitureItem, ProductLink, Dimensions


def load_catalog() -> Tuple[List[FurnitureItem], List[ProductLink]]:
    with open(settings.catalog_path, "r", encoding="utf-8") as handle:
        data = json.load(handle)

    items = [
        FurnitureItem(
            id=item["id"],
            name=item["name"],
            category=item["category"],
            dimensions=Dimensions(**item["dimensions"]),
            styleTags=item["styleTags"],
            modelUrl=item["modelUrl"],
            thumbnailUrl=item.get("thumbnailUrl"),
        )
        for item in data.get("items", [])
    ]

    links = [
        ProductLink(
            id=link["id"],
            furnitureItemId=link["furnitureItemId"],
            retailer=link["retailer"],
            url=link["url"],
            price=link.get("price"),
        )
        for link in data.get("productLinks", [])
    ]

    return items, links
