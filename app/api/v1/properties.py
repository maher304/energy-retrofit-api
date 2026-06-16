from __future__ import annotations

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps import db_session
from app.core.exceptions import NotFoundError
from app.schemas.property import PropertyCreate, PropertyRead, PropertyUpdate
from app.services.property_service import PropertyService

router = APIRouter()


def get_property_service(db: Session = Depends(db_session)) -> PropertyService:
    return PropertyService(db)


@router.post("", response_model=PropertyRead, status_code=status.HTTP_201_CREATED)
def create_property(
    payload: PropertyCreate,
    service: PropertyService = Depends(get_property_service),
) -> PropertyRead:
    return service.create(payload)


@router.get("", response_model=list[PropertyRead])
def list_properties(service: PropertyService = Depends(get_property_service)) -> list[PropertyRead]:
    return service.list()


@router.get("/{property_id}", response_model=PropertyRead)
def get_property(property_id: int, service: PropertyService = Depends(get_property_service)) -> PropertyRead:
    return service.get(property_id)


@router.put("/{property_id}", response_model=PropertyRead)
def update_property(
    property_id: int,
    payload: PropertyUpdate,
    service: PropertyService = Depends(get_property_service),
) -> PropertyRead:
    return service.update(property_id, payload)


@router.delete("/{property_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_property(property_id: int, service: PropertyService = Depends(get_property_service)) -> None:
    service.delete(property_id)

