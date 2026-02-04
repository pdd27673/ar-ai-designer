import { useState } from "react";
import type { AnalyzeRoomResponse } from "@shared/types";

type Props = {
  onAnalysisReady: (analysis: AnalyzeRoomResponse["analysis"]) => void;
};

export function RoomUploader({ onAnalysisReady }: Props) {
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const submit = async () => {
    if (!file) return;
    setLoading(true);
    setError(null);
    const formData = new FormData();
    formData.append("image", file);

    try {
      const res = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/analyze-room`, {
        method: "POST",
        body: formData
      });
      if (!res.ok) {
        throw new Error("Failed to analyze room");
      }
      const data = (await res.json()) as AnalyzeRoomResponse;
      onAnalysisReady(data.analysis);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unknown error");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="card">
      <h2>1. Upload a room photo</h2>
      <input
        className="input"
        type="file"
        accept="image/*"
        onChange={(event) => setFile(event.target.files?.[0] ?? null)}
      />
      <button className="button" onClick={submit} disabled={!file || loading}>
        {loading ? "Analyzing..." : "Analyze room"}
      </button>
      {error && <p style={{ marginTop: 12, color: "#fca5a5" }}>{error}</p>}
    </div>
  );
}
