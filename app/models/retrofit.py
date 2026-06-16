from __future__ import annotations

from sqlalchemy import Float, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Retrofit(Base):
    __tablename__ = "retrofits"
    __table_args__ = (UniqueConstraint("name", name="uq_retrofits_name"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    cost: Mapped[float] = mapped_column(Float, nullable=False)
    energy_saving_percent: Mapped[float] = mapped_column(Float, nullable=False)
    carbon_reduction_percent: Mapped[float] = mapped_column(Float, nullable=False)

    recommendations: Mapped[list["Recommendation"]] = relationship(back_populates="retrofit")

