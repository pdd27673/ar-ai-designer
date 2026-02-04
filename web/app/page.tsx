"use client";

import { useState } from "react";
import type { AnalyzeRoomResponse, RecommendationsResponse, Recommendation, FurnitureItem } from "@shared/types";
import { RoomUploader } from "../components/RoomUploader";
import { Recommendations } from "../components/Recommendations";
import { ScenePreview } from "../components/ScenePreview";

export default function HomePage() {
  const [analysis, setAnalysis] = useState<AnalyzeRoomResponse["analysis"] | null>(null);
  const [recommendations, setRecommendations] = useState<Recommendation[]>([]);
  const [selected, setSelected] = useState<FurnitureItem | null>(null);

  const loadRecommendations = async (analysisId: string) => {
    const res = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/recommendations?analysis_id=${analysisId}`);
    if (!res.ok) {
      throw new Error("Failed to fetch recommendations");
    }
    const data = (await res.json()) as RecommendationsResponse;
    setRecommendations(data.recommendations);
  };

  const handleAnalysisReady = async (analysisData: AnalyzeRoomResponse["analysis"]) => {
    setAnalysis(analysisData);
    setSelected(null);
    try {
      await loadRecommendations(analysisData.id);
    } catch {
      setRecommendations([]);
    }
  };

  const handleSelect = (itemId: string) => {
    const match = recommendations.find((rec) => rec.item.id === itemId);
    setSelected(match?.item ?? null);
  };

  return (
    <>
      <RoomUploader onAnalysisReady={handleAnalysisReady} />
      <div className="card">
        <h2>Room analysis</h2>
        {analysis ? (
          <>
            <p style={{ marginTop: 8 }}>Style tags: {analysis.styleTags.join(", ")}</p>
            <p style={{ marginTop: 8 }}>
              Approx. dimensions: {analysis.dimensions.widthCm}cm × {analysis.dimensions.depthCm}cm ×{" "}
              {analysis.dimensions.heightCm}cm
            </p>
            <p style={{ marginTop: 8 }}>{analysis.notes}</p>
          </>
        ) : (
          <p style={{ marginTop: 8 }}>Upload a photo to see analysis details.</p>
        )}
      </div>
      <Recommendations recommendations={recommendations} onSelect={handleSelect} />
      <ScenePreview item={selected} />
    </>
  );
}
