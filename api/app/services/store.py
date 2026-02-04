from typing import Dict, Optional
from uuid import uuid4
from datetime import datetime, timezone

from api.app.models.schemas import RoomAnalysis


class InMemoryStore:
    def __init__(self) -> None:
        self.analyses: Dict[str, RoomAnalysis] = {}

    def save_analysis(self, analysis: RoomAnalysis) -> RoomAnalysis:
        self.analyses[analysis.id] = analysis
        return analysis

    def get_analysis(self, analysis_id: str) -> Optional[RoomAnalysis]:
        return self.analyses.get(analysis_id)

    def new_analysis_id(self) -> str:
        return str(uuid4())

    def now_iso(self) -> str:
        return datetime.now(timezone.utc).isoformat()


store = InMemoryStore()
