from __future__ import annotations

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class EnergyClass(str, Enum):
    a = "A"
    b = "B"
    c = "C"
    d = "D"
    e = "E"
    f = "F"
    g = "G"


class PropertyBase(BaseModel):
    address: str = Field(min_length=3, max_length=255)
    area_m2: float = Field(gt=0)
    construction_year: int = Field(ge=1800, le=2100)
    energy_class: EnergyClass
    annual_energy_consumption: float = Field(gt=0)
    heating_type: str = Field(min_length=1, max_length=100)


class PropertyCreate(PropertyBase):
    pass


class PropertyUpdate(BaseModel):
    address: str | None = Field(default=None, min_length=3, max_length=255)
    area_m2: float | None = Field(default=None, gt=0)
    construction_year: int | None = Field(default=None, ge=1800, le=2100)
    energy_class: EnergyClass | None = None
    annual_energy_consumption: float | None = Field(default=None, gt=0)
    heating_type: str | None = Field(default=None, min_length=1, max_length=100)


class PropertyRead(PropertyBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
