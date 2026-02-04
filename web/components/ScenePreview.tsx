import { Canvas } from "@react-three/fiber";
import { OrbitControls } from "@react-three/drei";
import type { FurnitureItem } from "@shared/types";

type Props = {
  item: FurnitureItem | null;
};

export function ScenePreview({ item }: Props) {
  return (
    <div className="card">
      <h2>3. Static 3D preview</h2>
      <div style={{ height: 320, marginTop: 12 }}>
        <Canvas camera={{ position: [2, 2, 2] }}>
          <ambientLight intensity={0.7} />
          <directionalLight position={[2, 4, 2]} intensity={0.8} />
          <mesh position={[0, 0, 0]}>
            <boxGeometry args={[2, 0.05, 2]} />
            <meshStandardMaterial color="#1e293b" />
          </mesh>
          <mesh position={[0, 0.3, 0]}>
            <boxGeometry args={[0.8, 0.6, 0.8]} />
            <meshStandardMaterial color="#64748b" />
          </mesh>
          <OrbitControls enablePan={false} />
        </Canvas>
      </div>
      {item ? (
        <p style={{ marginTop: 12 }}>
          Showing placeholder model for <strong>{item.name}</strong>. Replace with GLB loader next.
        </p>
      ) : (
        <p style={{ marginTop: 12 }}>Select a recommendation to preview.</p>
      )}
    </div>
  );
}
