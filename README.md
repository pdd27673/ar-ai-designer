# AI-Powered Interior Design Assistant with AR Visualization

An intelligent interior design application that transforms room photography into interactive, shoppable design experiences using AI and 3D visualization.

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 18+
- npm or pnpm

### Backend Setup
```bash
cd api
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
```

### Frontend Setup
```bash
cd web
npm install
cp .env.example .env.local
```

### Running Locally
```bash
# Terminal 1 - Start API
cd api
source venv/bin/activate
PYTHONPATH=/path/to/ar-ai-designer uvicorn api.app.main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2 - Start Frontend
cd web
npm run dev
```

Visit http://localhost:3000

### Running Tests
```bash
# Backend tests
cd api
source venv/bin/activate
PYTHONPATH=/path/to/ar-ai-designer pytest -v

# Frontend tests
cd web
npm test
```

## 📁 Project Structure

```
ar-ai-designer/
├── api/                    # FastAPI backend
│   ├── app/
│   │   ├── main.py        # API routes & middleware
│   │   ├── config.py      # Settings & environment
│   │   ├── models/        # Pydantic schemas
│   │   ├── services/      # Business logic (AI, catalog, recommendations)
│   │   └── utils/         # Utilities (cache)
│   ├── tests/             # Backend tests
│   └── requirements.txt
├── web/                    # Next.js frontend
│   ├── app/               # App router pages
│   ├── components/        # React components
│   └── package.json
├── packages/
│   └── shared/            # Shared TypeScript types
├── data/
│   └── seed_catalog.json  # Sample furniture catalog
└── infra/
    └── docker-compose.yml # Container orchestration
```

## ✅ Current Status

### ✅ Implemented (MVP)
- [x] FastAPI backend with async endpoints
- [x] Room photo upload & analysis flow
- [x] AI integration placeholders (depth, segmentation, CLIP, LLM)
- [x] Seed catalog (20-50 items with affiliate links)
- [x] Recommendation engine with style/dimension matching
- [x] Next.js frontend with TypeScript
- [x] Static 3D preview (placeholder cube scene)
- [x] TTL caching for inference results
- [x] Response time monitoring middleware
- [x] Health check endpoint
- [x] CORS configuration
- [x] Backend test suite (10 tests, all passing)
- [x] Frontend test suite skeleton
- [x] Docker configuration

### 🔄 Partially Implemented
- Fallback AI logic (works without real API keys)
- Basic 3D scene (placeholder, needs GLB loader)
- Affiliate product links (example URLs)

## 🚧 What's Needed for Production

### Critical (Must-Have Before Launch)

#### 1. **AI Model Integrations**
Configure hosted API providers in `api/.env`:
```bash
# Option 1: HuggingFace Inference API
DEPTH_API_URL=https://api-inference.huggingface.co/models/depth-anything/Depth-Anything-V2-Large
CLIP_API_URL=https://api-inference.huggingface.co/models/openai/clip-vit-large-patch14
SEGMENTATION_API_URL=https://api-inference.huggingface.co/models/facebook/sam-vit-huge

# Option 2: Replicate
# DEPTH_API_URL=https://api.replicate.com/v1/predictions
# (Include auth tokens as headers)

# LLM for room analysis
LLM_API_URL=https://api.anthropic.com/v1/messages
# Or OpenAI: https://api.openai.com/v1/chat/completions
```

**Implementation tasks:**
- Update `api/app/services/ai_providers.py` with real API calls
- Add authentication headers
- Handle rate limiting & retry logic
- Add proper error handling & fallback responses

#### 2. **Real Product Catalog**
Replace `data/seed_catalog.json` with actual inventory:

**Option A: Manual Curation**
- Source 50-100 furniture items from multiple retailers
- Download or generate GLB/GLTF 3D models
- Normalize dimensions, style tags, product links

**Option B: Automated Scraping**
- Build web scrapers for major retailers (Wayfair, IKEA, Amazon)
- Use Rainforest API for Amazon products
- Set up periodic catalog refresh

**Required fields per item:**
- Accurate dimensions (critical for fit)
- High-quality 3D models (GLB format, <5MB)
- Affiliate/product URLs
- Price & retailer info

#### 3. **Object Storage for Assets**
Set up cloud storage for images and 3D models:
```bash
# Choose one:
STORAGE_PROVIDER=s3  # AWS S3
# STORAGE_PROVIDER=r2  # Cloudflare R2
# STORAGE_PROVIDER=gcs  # Google Cloud Storage

STORAGE_BUCKET=ar-designer-assets
STORAGE_BASE_URL=https://cdn.yourapp.com
```

**Tasks:**
- Implement upload handler in `api/app/services/storage.py`
- Add image preprocessing (resize, optimize)
- Set up CDN for 3D model delivery
- Configure CORS for asset access

#### 4. **Database Setup**
Migrate from in-memory storage to PostgreSQL:

**Schema migration:**
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE,
    created_at TIMESTAMP
);

CREATE TABLE rooms (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    image_url TEXT,
    image_hash VARCHAR(64) UNIQUE,
    created_at TIMESTAMP
);

CREATE TABLE analyses (
    id UUID PRIMARY KEY,
    room_id UUID REFERENCES rooms(id),
    style_tags TEXT[],
    style_embedding vector(512),  -- requires pgvector
    dimensions JSONB,
    notes TEXT,
    created_at TIMESTAMP
);

CREATE TABLE furniture_items (
    id UUID PRIMARY KEY,
    name VARCHAR(255),
    category VARCHAR(100),
    dimensions JSONB,
    style_tags TEXT[],
    model_url TEXT,
    thumbnail_url TEXT,
    created_at TIMESTAMP
);

CREATE TABLE product_links (
    id UUID PRIMARY KEY,
    furniture_item_id UUID REFERENCES furniture_items(id),
    retailer VARCHAR(100),
    url TEXT,
    price DECIMAL(10, 2),
    created_at TIMESTAMP
);
```

**Connection:**
```bash
DATABASE_URL=postgresql://user:pass@host:5432/ar_designer
```

**Tasks:**
- Add SQLAlchemy or asyncpg
- Create migration scripts (Alembic)
- Update `api/app/services/store.py` with DB queries
- Add pgvector for embedding similarity search

#### 5. **Real 3D Model Loading**
Enhance `web/components/ScenePreview.tsx`:

```typescript
import { useGLTF } from '@react-three/drei';

function FurnitureModel({ url }: { url: string }) {
  const { scene } = useGLTF(url);
  return <primitive object={scene} />;
}
```

**Tasks:**
- Implement GLB loader with error handling
- Add loading states & progress indicators
- Optimize model complexity (LOD)
- Add basic material adjustments (color, scale)

#### 6. **Authentication & User Management**
Add user auth with Clerk or Supabase:

```typescript
// web/app/layout.tsx
import { ClerkProvider } from '@clerk/nextjs';

export default function RootLayout({ children }) {
  return (
    <ClerkProvider>
      <html lang="en">
        <body>{children}</body>
      </html>
    </ClerkProvider>
  );
}
```

**Backend:**
```python
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer

security = HTTPBearer()

async def get_current_user(token: str = Depends(security)):
    # Verify JWT with Clerk/Supabase
    return user_id
```

### Important (Production Quality)

#### 7. **Error Handling & Monitoring**
- Integrate Sentry for error tracking
- Add structured logging (JSON format)
- Set up health checks & uptime monitoring
- Add API rate limiting per user

#### 8. **Performance Optimization**
- Implement Redis for distributed caching
- Add database connection pooling
- Enable Next.js image optimization
- Set up CDN for static assets
- Add API response compression

#### 9. **Security Hardening**
- Add input validation & sanitization
- Implement CSRF protection
- Set up rate limiting & DDoS protection
- Add API key rotation
- Enable HTTPS only
- Scan for vulnerabilities (npm audit, safety)

#### 10. **Dimensional Accuracy**
- Improve depth estimation accuracy
- Add camera calibration hints
- Implement room measurement tools
- Add AR scale markers
- Show confidence scores for fit

### Nice-to-Have (Future Enhancements)

#### 11. **Native Mobile AR**
- React Native app with ARKit/ARCore
- True AR placement with plane detection
- Real-time lighting & shadows
- Share AR scenes

#### 12. **Advanced Features**
- Multi-room support
- Save/share design boards
- Social features (follow designers)
- AI style suggestions
- Budget filters
- Room color palette extraction
- Furniture arrangement optimization

#### 13. **Monetization**
- Affiliate commission tracking
- Premium features (more recommendations, etc.)
- Designer marketplace
- White-label for retailers

## 🏗️ Deployment Guide

### Option 1: Managed Services (Recommended)

**Frontend:** Vercel
```bash
cd web
vercel
```

**Backend:** Railway or Render
```bash
cd api
# Connect git repo in Railway/Render dashboard
# Set environment variables
# Deploy
```

**Database:** Supabase or Neon (managed Postgres with pgvector)

**Storage:** Cloudflare R2 (cheaper than S3)

### Option 2: Docker Compose (Self-hosted)
```bash
cd infra
docker-compose up -d
```

### Option 3: Kubernetes (Enterprise)
Create deployment manifests:
- Frontend: Next.js deployment + service
- Backend: FastAPI deployment + HPA
- Database: StatefulSet (or managed)
- Ingress: NGINX with TLS

## 📊 Testing Strategy

### Backend
```bash
pytest -v                    # Run all tests
pytest --cov=api            # Coverage report
pytest -k test_cache        # Run specific tests
```

### Frontend
```bash
npm test                    # Watch mode
npm run test:ci             # CI mode
```

### E2E Tests (TODO)
- Playwright for full user flows
- Test upload → analysis → recommendations → 3D preview

## 🔐 Environment Variables Reference

### Backend (`api/.env`)
```
DEPTH_API_URL=<depth estimation API>
SEGMENTATION_API_URL=<SAM API>
CLIP_API_URL=<CLIP embedding API>
LLM_API_URL=<Claude/GPT API>
DATABASE_URL=<postgres connection string>
REDIS_URL=<redis connection string>
STORAGE_BASE_URL=<CDN URL>
CATALOG_PATH=../data/seed_catalog.json
CACHE_TTL_SECONDS=900
SENTRY_DSN=<sentry project DSN>
```

### Frontend (`web/.env.local`)
```
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=<clerk key>
```

## 📝 API Documentation

Once running, visit:
- API docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🤝 Contributing

1. Run tests before committing
2. Follow existing code style
3. Update tests for new features
4. Keep README updated

## 📄 License

MIT (or your chosen license)

---

## 🎯 Next Steps to Production

**Week 1:**
1. Configure hosted AI APIs (HuggingFace or Replicate)
2. Set up Supabase database + pgvector
3. Implement GLB model loader
4. Deploy to Railway + Vercel

**Week 2:**
5. Build catalog of 50+ items with real 3D models
6. Add Clerk authentication
7. Set up Cloudflare R2 for storage
8. Configure Sentry monitoring

**Week 3:**
9. Performance optimization & caching
10. Security audit & fixes
11. User acceptance testing
12. Soft launch with beta users

**Ongoing:**
- Monitor metrics & errors
- Expand catalog
- Collect user feedback
- Iterate on recommendation algorithm
