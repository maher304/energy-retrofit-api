from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.property import Property


class PropertyRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, property_obj: Property) -> Property:
        self.db.add(property_obj)
        self.db.commit()
        self.db.refresh(property_obj)
        return property_obj

    def list(self) -> list[Property]:
        return list(self.db.scalars(select(Property).order_by(Property.id)))

    def get(self, property_id: int) -> Property | None:
        return self.db.get(Property, property_id)

    def update(self, property_obj: Property) -> Property:
        self.db.add(property_obj)
        self.db.commit()
        self.db.refresh(property_obj)
        return property_obj

    def delete(self, property_obj: Property) -> None:
        self.db.delete(property_obj)
        self.db.commit()

