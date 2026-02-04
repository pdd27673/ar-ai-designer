export type Dimensions = {
  widthCm: number;
  depthCm: number;
  heightCm: number;
};

export type RoomAnalysis = {
  id: string;
  roomName?: string;
  imageUrl?: string;
  imageHash: string;
  styleTags: string[];
  styleEmbedding?: number[];
  dimensions: Dimensions;
  notes: string;
  createdAt: string;
};

export type FurnitureItem = {
  id: string;
  name: string;
  category: string;
  dimensions: Dimensions;
  styleTags: string[];
  modelUrl: string;
  thumbnailUrl?: string;
};

export type ProductLink = {
  id: string;
  furnitureItemId: string;
  retailer: string;
  url: string;
  price?: string;
};

export type Recommendation = {
  item: FurnitureItem;
  score: number;
  reason: string;
  productLinks: ProductLink[];
};

export type AnalyzeRoomResponse = {
  analysis: RoomAnalysis;
};

export type RecommendationsResponse = {
  analysisId: string;
  recommendations: Recommendation[];
};
