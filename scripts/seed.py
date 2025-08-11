"""Seed the database with sample data.
Run with: `docker compose exec api python scripts/seed.py`
"""

import os
import sys

from sqlalchemy import select
from sqlalchemy.orm import Session

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.core.config import settings  # noqa: E402
from app.core.database import SessionLocal  # noqa: E402
from app.models.activity import Activity  # noqa: E402
from app.models.building import Building  # noqa: E402
from app.models.organization import Organization  # noqa: E402
from app.models.organization_phone import OrganizationPhone  # noqa: E402


def ensure_activity(
    session: Session, name: str, parent: Activity | None, depth: int
) -> Activity:
    if depth > int(settings.max_activity_depth):
        raise ValueError(
            f"Activity depth exceeded {settings.max_activity_depth} levels"
        )
    stmt = select(Activity).where(
        Activity.name == name, Activity.parent_id == (parent.id if parent else None)
    )
    act = session.scalars(stmt).first()
    if act:
        return act
    act = Activity(name=name, parent=parent, depth=depth)
    session.add(act)
    session.flush()
    return act


def seed():
    session = SessionLocal()
    try:
        # Buildings (Moscow-ish dummy coords)
        b1 = Building(
            address="г. Москва, ул. Ленина 1, офис 3",
            latitude=55.7522,
            longitude=37.6156,
        )
        b2 = Building(
            address="г. Москва, ул. Блюхера 32/1",
            latitude=55.7600,
            longitude=37.6200,
        )
        session.add_all([b1, b2])

        # Activities
        food = ensure_activity(session, "Еда", None, 1)
        meat = ensure_activity(session, "Мясная продукция", food, 2)
        dairy = ensure_activity(session, "Молочная продукция", food, 2)

        autos = ensure_activity(session, "Автомобили", None, 1)
        cars = ensure_activity(session, "Легковые", autos, 2)
        parts = ensure_activity(session, "Запчасти", cars, 3)

        # Organizations
        o1 = Organization(name="ООО Рога и Копыта", building=b2)
        o1.phones = [
            OrganizationPhone(phone="2-222-222"),
            OrganizationPhone(phone="8-923-666-13-13"),
        ]
        o1.activities = [meat, dairy]

        o2 = Organization(name="ИП Молочная Река", building=b1)
        o2.phones = [OrganizationPhone(phone="3-333-333")]
        o2.activities = [dairy]

        o3 = Organization(name="АвтоМир", building=b1)
        o3.phones = [OrganizationPhone(phone="+7 495 000-00-00")]
        o3.activities = [cars, parts]

        session.add_all([o1, o2, o3])
        session.commit()
        print("Seed complete.")
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


if __name__ == "__main__":
    seed()
