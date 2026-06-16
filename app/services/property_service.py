from __future__ import annotations

from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.models.property import Property
from app.repositories.property_repository import PropertyRepository
from app.schemas.property import PropertyCreate, PropertyUpdate


class PropertyService:
    def __init__(self, db: Session) -> None:
        self.repository = PropertyRepository(db)

    def create(self, payload: PropertyCreate) -> Property:
        property_obj = Property(**payload.model_dump(mode="json"))
        return self.repository.create(property_obj)

    def list(self) -> list[Property]:
        return self.repository.list()

    def get(self, property_id: int) -> Property:
        property_obj = self.repository.get(property_id)
        if property_obj is None:
            raise NotFoundError(f"Property {property_id} not found")
        return property_obj

    def update(self, property_id: int, payload: PropertyUpdate) -> Property:
        property_obj = self.get(property_id)
        updates = payload.model_dump(exclude_unset=True, mode="json")
        for key, value in updates.items():
            setattr(property_obj, key, value)
        return self.repository.update(property_obj)

    def delete(self, property_id: int) -> None:
        property_obj = self.get(property_id)
        self.repository.delete(property_obj)
