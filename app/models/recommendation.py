from __future__ import annotations

from sqlalchemy import Float, ForeignKey, Integer, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Recommendation(Base):
    __tablename__ = "recommendations"
    __table_args__ = (
        UniqueConstraint("property_id", "retrofit_id", name="uq_recommendations_property_retrofit"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    property_id: Mapped[int] = mapped_column(ForeignKey("properties.id", ondelete="CASCADE"), nullable=False)
    retrofit_id: Mapped[int] = mapped_column(ForeignKey("retrofits.id", ondelete="RESTRICT"), nullable=False)
    estimated_cost: Mapped[float] = mapped_column(Float, nullable=False)
    estimated_energy_saved: Mapped[float] = mapped_column(Float, nullable=False)
    estimated_money_saved: Mapped[float] = mapped_column(Float, nullable=False)
    carbon_reduction: Mapped[float] = mapped_column(Float, nullable=False)
    payback_years: Mapped[float] = mapped_column(Float, nullable=False)

    property: Mapped["Property"] = relationship(back_populates="recommendations")
    retrofit: Mapped["Retrofit"] = relationship(back_populates="recommendations")

