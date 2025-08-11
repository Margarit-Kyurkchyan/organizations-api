from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.building import Building


class BuildingService:
    @staticmethod
    def get_building(session: Session, building_id: int) -> Building | None:
        return session.get(Building, building_id)

    @staticmethod
    def list_buildings(session: Session):
        return session.scalars(select(Building)).all()
