from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import db_session
from app.schemas.recommendation import RecommendationRead
from app.services.recommendation_service import RecommendationService

router = APIRouter()


def get_recommendation_service(db: Session = Depends(db_session)) -> RecommendationService:
    return RecommendationService(db)


@router.post("/{property_id}", response_model=list[RecommendationRead])
def create_recommendations(
    property_id: int,
    service: RecommendationService = Depends(get_recommendation_service),
) -> list[RecommendationRead]:
    recommendations = service.create_for_property(property_id)
    return [
        RecommendationRead(
            id=item.id,
            property_id=item.property_id,
            retrofit_id=item.retrofit_id,
            retrofit_name=item.retrofit.name,
            estimated_cost=item.estimated_cost,
            estimated_energy_saved=item.estimated_energy_saved,
            estimated_money_saved=item.estimated_money_saved,
            carbon_reduction=item.carbon_reduction,
            payback_years=item.payback_years,
        )
        for item in recommendations
    ]

