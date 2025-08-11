from typing import List

from pydantic import BaseModel, ConfigDict

from app.schemas.activity import ActivityBase
from app.schemas.building import BuildingBase


class OrganizationPhoneOut(BaseModel):
    phone: str

    model_config = ConfigDict(from_attributes=True)


class OrganizationOut(BaseModel):
    id: int
    name: str
    building: BuildingBase
    activities: List[ActivityBase]
    phones: List[OrganizationPhoneOut]

    model_config = ConfigDict(from_attributes=True)
