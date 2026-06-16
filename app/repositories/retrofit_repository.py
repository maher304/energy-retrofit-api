from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.retrofit import Retrofit


class RetrofitRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, retrofit: Retrofit) -> Retrofit:
        self.db.add(retrofit)
        self.db.commit()
        self.db.refresh(retrofit)
        return retrofit

    def list(self) -> list[Retrofit]:
        return list(self.db.scalars(select(Retrofit).order_by(Retrofit.id)))

    def get(self, retrofit_id: int) -> Retrofit | None:
        return self.db.get(Retrofit, retrofit_id)

    def get_by_name(self, name: str) -> Retrofit | None:
        statement = select(Retrofit).where(Retrofit.name == name)
        return self.db.scalar(statement)

