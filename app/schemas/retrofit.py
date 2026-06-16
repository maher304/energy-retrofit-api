from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class RetrofitBase(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    description: str | None = Field(default=None, max_length=2000)
    cost: float = Field(gt=0)
    energy_saving_percent: float = Field(ge=0)
    carbon_reduction_percent: float = Field(ge=0)


class RetrofitCreate(RetrofitBase):
    pass


class RetrofitRead(RetrofitBase):
    model_config = ConfigDict(from_attributes=True)

    id: int

