# Seed Catalog Data

This directory contains the furniture product catalog used by the application.

## Current Catalog Status

The `seed_catalog.json` file now contains **12 real furniture items** from Wayfair and Amazon with:
- ✅ Real product names and descriptions
- ✅ Actual dimensions (converted to cm)
- ✅ Real prices
- ✅ Working product URLs for purchase

### Product Sources

- **Wayfair**: Sofas, bookshelves, coffee tables
- **Amazon**: Chairs, rugs, dining sets
- **Sketchfab**: Free 3D models (for reference)

## 3D Model URLs - Action Required

⚠️ **Important**: The `modelUrl` fields currently use placeholder URLs. You'll need to replace these with actual GLB/GLTF model files.

### Options for 3D Models:

#### 1. **Download from Sketchfab** (Free - with attribution)
- Visit https://sketchfab.com/
- Search for furniture matching your catalog items
- Filter by "Downloadable" and "CC Attribution" license
- Download as GLB format
- Upload to your CDN/storage

**Recommended free models**:
- Chesterfield Sofa: https://sketchfab.com/3d-models/chesterfield-sofa-66ba4225efaa4de59d9a9b7086363199
- Leather Armchair: https://sketchfab.com/3d-models/leather-armchair-coffee-table-floorlamp-fcce92a09de84456a071ea6117b57cbc
- Contemporary Sofa: https://sketchfab.com/3d-models/contemporary-sofa-free-762b7f87af0b4d9a87c9d97f82e01712

#### 2. **Purchase from Model Marketplaces**
- TurboSquid: https://www.turbosquid.com/
- CGTrader: https://www.cgtrader.com/
- RenderHub: https://www.renderhub.com/

#### 3. **Commission Custom Models**
- Hire 3D artists on Fiverr or Upwork
- Ensure they deliver in GLB/GLTF format
- Optimize for web (keep under 5MB per model)

#### 4. **AI-Generated Models**
- Tripo3D: https://www.tripo3d.ai/
- Meshy: https://www.meshy.ai/
- CSM (Cube, Sphere, Model): https://csm.ai/

### Model Requirements

For best performance:
- **Format**: GLB (binary GLTF)
- **File Size**: <5MB per model
- **Textures**: Embedded in GLB
- **Polygon Count**: <50k triangles for real-time rendering
- **Optimization**: Run through gltf-pipeline for compression

### Converting Models to GLB

If you have models in other formats (OBJ, FBX, etc.):

```bash
# Install gltf-pipeline
npm install -g gltf-pipeline

# Convert and optimize
gltf-pipeline -i model.gltf -o model.glb -d
```

Or use online converters:
- https://products.aspose.app/3d/conversion
- https://imagetostl.com/convert/file/gltf/to/glb

## Catalog Schema

Each item in `items` array:
```json
{
  "id": "unique-identifier",
  "name": "Product Name",
  "category": "sofa|chair|table|rug|bookshelf|coffee-table|dining-table",
  "dimensions": {
    "widthCm": 100.0,
    "depthCm": 80.0,
    "heightCm": 75.0
  },
  "styleTags": ["modern", "neutral", "mid-century"],
  "modelUrl": "https://your-cdn.com/models/item.glb",
  "thumbnailUrl": "https://your-cdn.com/thumbs/item.jpg"
}
```

Each product link in `productLinks` array:
```json
{
  "id": "link-unique-id",
  "furnitureItemId": "matches-item-id",
  "retailer": "Amazon|Wayfair|IKEA|Target|etc",
  "url": "https://retailer.com/product",
  "price": "$99.99"
}
```

## Expanding the Catalog

To add more items:

1. Research products on retailer websites
2. Note exact dimensions (convert to cm)
3. Copy product name and URL
4. Find or create matching 3D model
5. Add to `items` array with unique ID
6. Add corresponding entry in `productLinks`
7. Ensure style tags are consistent with existing items

### Style Tag Guide

Common style tags:
- **Aesthetic**: modern, contemporary, traditional, rustic, industrial, scandinavian, bohemian, mid-century
- **Color**: neutral, warm, cool, dark, light, beige, gray, white, black
- **Material**: wood, metal, leather, fabric, glass, bamboo
- **Features**: storage, minimal, geometric, vintage, cozy

## Next Steps

1. **Immediate**: Replace modelUrl placeholders with actual GLB files
2. **Short-term**: Expand catalog to 50-100 items across all categories
3. **Medium-term**: Add proper thumbnail images from product pages
4. **Long-term**: Integrate automated product feed from affiliate APIs

## Product Data Freshness

The current catalog was compiled on **2026-02-04**. Prices and availability may change. Consider:
- Setting up automated price updates via APIs
- Checking affiliate links periodically
- Updating product availability status
