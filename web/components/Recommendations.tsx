import type { Recommendation } from "@shared/types";

type Props = {
  recommendations: Recommendation[];
  onSelect: (id: string) => void;
};

export function Recommendations({ recommendations, onSelect }: Props) {
  return (
    <div className="card">
      <h2>2. Recommendations</h2>
      <ul className="list">
        {recommendations.map((rec) => (
          <li key={rec.item.id}>
            <strong>{rec.item.name}</strong>
            <div className="badge">{rec.item.category}</div>
            <p style={{ marginTop: 6 }}>{rec.reason}</p>
            <button className="button" style={{ marginTop: 10 }} onClick={() => onSelect(rec.item.id)}>
              Preview
            </button>
            {rec.productLinks.length > 0 && (
              <p style={{ marginTop: 6 }}>
                Buy:{" "}
                <a href={rec.productLinks[0].url} target="_blank" rel="noreferrer">
                  {rec.productLinks[0].retailer}
                </a>
              </p>
            )}
          </li>
        ))}
      </ul>
    </div>
  );
}
