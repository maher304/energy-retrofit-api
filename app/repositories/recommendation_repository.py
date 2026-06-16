from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.recommendation import Recommendation


class RecommendationRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, recommendation: Recommendation) -> Recommendation:
        self.db.add(recommendation)
        self.db.commit()
        self.db.refresh(recommendation)
        return recommendation

    def get_by_property_and_retrofit(self, property_id: int, retrofit_id: int) -> Recommendation | None:
        statement = select(Recommendation).where(
            Recommendation.property_id == property_id,
            Recommendation.retrofit_id == retrofit_id,
        )
        return self.db.scalar(statement)

    def list_by_property(self, property_id: int) -> list[Recommendation]:
        statement = select(Recommendation).where(Recommendation.property_id == property_id)
        return list(self.db.scalars(statement.order_by(Recommendation.id)))

