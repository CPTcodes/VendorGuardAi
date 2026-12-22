
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class VendorCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    website: str | None = None
    industry: str | None = None
    country: str | None = None


class VendorRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    website: str | None
    industry: str | None
    country: str | None
    status: Literal["pending", "active", "inactive"]
    created_at: datetime
