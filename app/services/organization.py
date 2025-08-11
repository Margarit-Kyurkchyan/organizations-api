from sqlalchemy import and_, func, literal, select
from sqlalchemy.orm import Session, joinedload

from app.models.building import Building
from app.models.organization import Organization, organization_activity

EARTH_RADIUS_KM = 6371.0


class OrganizationService:
    @staticmethod
    def get_by_id(session: Session, org_id: int) -> Organization | None:
        stmt = (
            select(Organization)
            .options(
                joinedload(Organization.building),
                joinedload(Organization.phones),
                joinedload(Organization.activities),
            )
            .where(Organization.id == org_id)
        )
        return session.scalars(stmt).first()

    @staticmethod
    def list_by_building(session: Session, building_id: int):
        stmt = (
            select(Organization)
            .options(joinedload(Organization.building))
            .where(Organization.building_id == building_id)
        )
        return session.scalars(stmt).all()

    @staticmethod
    def list_by_activity_ids(session: Session, activity_ids: list[int]):
        if not activity_ids:
            return []
        stmt = (
            select(Organization)
            .join(
                organization_activity,
                organization_activity.c.organization_id == Organization.id,
            )
            .where(organization_activity.c.activity_id.in_(activity_ids))
            .options(joinedload(Organization.building))
            .distinct()
        )
        return session.scalars(stmt).all()

    @staticmethod
    def search_by_name(session: Session, name: str):
        dialect = session.bind.dialect.name if session.bind else ""
        if dialect == "postgresql":
            pattern = f"%{name}%"
            stmt = select(Organization).where(Organization.name.ilike(pattern))
            return session.scalars(stmt).all()

        candidates = session.scalars(select(Organization)).all()
        q = name.casefold()
        return [o for o in candidates if q in o.name.casefold()]

    @staticmethod
    def list_within_rectangle(
        session: Session,
        min_lat: float,
        max_lat: float,
        min_lon: float,
        max_lon: float,
    ):
        stmt = (
            select(Organization)
            .join(Building, Building.id == Organization.building_id)
            .where(
                and_(
                    Building.latitude >= min_lat,
                    Building.latitude <= max_lat,
                    Building.longitude >= min_lon,
                    Building.longitude <= max_lon,
                )
            )
        )
        return session.scalars(stmt).all()

    @staticmethod
    def list_near_point(session: Session, lat: float, lon: float, radius_km: float):
        lat_r = func.radians(lat)
        lon_r = func.radians(lon)

        d = (
            EARTH_RADIUS_KM
            * 2
            * func.asin(
                func.sqrt(
                    func.pow(
                        func.sin((func.radians(Building.latitude) - lat_r) / 2),
                        literal(2),
                    )
                    + func.cos(lat_r)
                    * func.cos(func.radians(Building.latitude))
                    * func.pow(
                        func.sin((func.radians(Building.longitude) - lon_r) / 2),
                        literal(2),
                    )
                )
            )
        )

        stmt = (
            select(Organization)
            .join(Building, Building.id == Organization.building_id)
            .where(d <= radius_km)
        )
        return session.scalars(stmt).all()
