from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, Float, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Property(Base):
    __tablename__ = "properties"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    address: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    area_m2: Mapped[float] = mapped_column(Float, nullable=False)
    construction_year: Mapped[int] = mapped_column(Integer, nullable=False)
    energy_class: Mapped[str] = mapped_column(String(2), nullable=False, index=True)
    annual_energy_consumption: Mapped[float] = mapped_column(Float, nullable=False)
    heating_type: Mapped[str] = mapped_column(String(100), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    recommendations: Mapped[list["Recommendation"]] = relationship(
        back_populates="property",
        cascade="all, delete-orphan",
    )
