from __future__ import annotations

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps import db_session
from app.schemas.retrofit import RetrofitCreate, RetrofitRead
from app.services.retrofit_service import RetrofitService

router = APIRouter()


def get_retrofit_service(db: Session = Depends(db_session)) -> RetrofitService:
    return RetrofitService(db)


@router.post("", response_model=RetrofitRead, status_code=status.HTTP_201_CREATED)
def create_retrofit(
    payload: RetrofitCreate,
    service: RetrofitService = Depends(get_retrofit_service),
) -> RetrofitRead:
    return service.create(payload)


@router.get("", response_model=list[RetrofitRead])
def list_retrofits(service: RetrofitService = Depends(get_retrofit_service)) -> list[RetrofitRead]:
    return service.list()


@router.get("/{retrofit_id}", response_model=RetrofitRead)
def get_retrofit(retrofit_id: int, service: RetrofitService = Depends(get_retrofit_service)) -> RetrofitRead:
    return service.get(retrofit_id)

