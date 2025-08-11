from pydantic import BaseModel, ConfigDict


class ActivityBase(BaseModel):
    id: int
    name: str
    parent_id: int | None
    depth: int

    model_config = ConfigDict(from_attributes=True)
