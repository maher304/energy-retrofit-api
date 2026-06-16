from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class RecommendationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    property_id: int
    retrofit_id: int
    retrofit_name: str
    estimated_cost: float
    estimated_energy_saved: float
    estimated_money_saved: float
    carbon_reduction: float
    payback_years: float

