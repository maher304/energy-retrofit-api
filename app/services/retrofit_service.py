from __future__ import annotations

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.models.retrofit import Retrofit
from app.repositories.retrofit_repository import RetrofitRepository
from app.schemas.retrofit import RetrofitCreate


class RetrofitService:
    def __init__(self, db: Session) -> None:
        self.repository = RetrofitRepository(db)

    def create(self, payload: RetrofitCreate) -> Retrofit:
        existing = self.repository.get_by_name(payload.name)
        if existing is not None:
            raise ConflictError(f"Retrofit '{payload.name}' already exists")
        retrofit = Retrofit(**payload.model_dump())
        try:
            return self.repository.create(retrofit)
        except IntegrityError as exc:
            raise ConflictError("Unable to create retrofit") from exc

    def list(self) -> list[Retrofit]:
        return self.repository.list()

    def get(self, retrofit_id: int) -> Retrofit:
        retrofit = self.repository.get(retrofit_id)
        if retrofit is None:
            raise NotFoundError(f"Retrofit {retrofit_id} not found")
        return retrofit

