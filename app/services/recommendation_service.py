from __future__ import annotations

from dataclasses import dataclass

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import NotFoundError
from app.models.recommendation import Recommendation
from app.models.retrofit import Retrofit
from app.repositories.property_repository import PropertyRepository
from app.repositories.recommendation_repository import RecommendationRepository
from app.repositories.retrofit_repository import RetrofitRepository
from app.schemas.property import EnergyClass


@dataclass(frozen=True)
class RetrofitDefinition:
    name: str
    description: str
    cost: float
    energy_saving_percent: float
    carbon_reduction_percent: float


DEFAULT_RETROFITS: dict[str, RetrofitDefinition] = {
    "Wall insulation": RetrofitDefinition(
        name="Wall insulation",
        description="Improve wall insulation to reduce heat loss.",
        cost=8000.0,
        energy_saving_percent=25.0,
        carbon_reduction_percent=20.0,
    ),
    "Heat pump": RetrofitDefinition(
        name="Heat pump",
        description="Replace fossil heating with a high-efficiency heat pump.",
        cost=15000.0,
        energy_saving_percent=40.0,
        carbon_reduction_percent=35.0,
    ),
    "Solar panels": RetrofitDefinition(
        name="Solar panels",
        description="Install rooftop photovoltaic panels.",
        cost=12000.0,
        energy_saving_percent=30.0,
        carbon_reduction_percent=25.0,
    ),
    "Double-glazed windows": RetrofitDefinition(
        name="Double-glazed windows",
        description="Upgrade windows for better thermal performance.",
        cost=6000.0,
        energy_saving_percent=15.0,
        carbon_reduction_percent=10.0,
    ),
    "Roof insulation": RetrofitDefinition(
        name="Roof insulation",
        description="Add insulation to reduce roof heat loss.",
        cost=5000.0,
        energy_saving_percent=18.0,
        carbon_reduction_percent=12.0,
    ),
}


class RecommendationService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.property_repository = PropertyRepository(db)
        self.recommendation_repository = RecommendationRepository(db)
        self.retrofit_repository = RetrofitRepository(db)

    def _rule_names(self, property_obj) -> list[str]:
        names: list[str] = []
        if property_obj.energy_class in {EnergyClass.e.value, EnergyClass.f.value, EnergyClass.g.value}:
            names.extend(["Wall insulation", "Heat pump", "Solar panels"])
        if property_obj.area_m2 > 150:
            names.append("Solar panels")
        if property_obj.construction_year < 2000:
            names.extend(["Double-glazed windows", "Roof insulation"])
        return list(dict.fromkeys(names))

    def _get_or_create_default_retrofit(self, name: str) -> Retrofit:
        retrofit = self.retrofit_repository.get_by_name(name)
        if retrofit is not None:
            return retrofit
        definition = DEFAULT_RETROFITS[name]
        retrofit = Retrofit(
            name=definition.name,
            description=definition.description,
            cost=definition.cost,
            energy_saving_percent=definition.energy_saving_percent,
            carbon_reduction_percent=definition.carbon_reduction_percent,
        )
        return self.retrofit_repository.create(retrofit)

    def create_for_property(self, property_id: int) -> list[Recommendation]:
        property_obj = self.property_repository.get(property_id)
        if property_obj is None:
            raise NotFoundError(f"Property {property_id} not found")

        recommendation_names = self._rule_names(property_obj)
        recommendations: list[Recommendation] = []

        for retrofit_name in recommendation_names:
            retrofit = self._get_or_create_default_retrofit(retrofit_name)
            existing = self.recommendation_repository.get_by_property_and_retrofit(property_obj.id, retrofit.id)
            if existing is not None:
                recommendations.append(existing)
                continue

            saved_kwh = property_obj.annual_energy_consumption * retrofit.energy_saving_percent / 100.0
            money_saved = saved_kwh * settings.electricity_price
            carbon_reduction = property_obj.annual_energy_consumption * retrofit.carbon_reduction_percent / 100.0
            payback_years = retrofit.cost / money_saved if money_saved > 0 else 0.0

            recommendation = Recommendation(
                property_id=property_obj.id,
                retrofit_id=retrofit.id,
                estimated_cost=retrofit.cost,
                estimated_energy_saved=saved_kwh,
                estimated_money_saved=money_saved,
                carbon_reduction=carbon_reduction,
                payback_years=payback_years,
            )
            try:
                recommendations.append(self.recommendation_repository.create(recommendation))
            except IntegrityError:
                existing = self.recommendation_repository.get_by_property_and_retrofit(property_obj.id, retrofit.id)
                if existing is not None:
                    recommendations.append(existing)

        return recommendations
