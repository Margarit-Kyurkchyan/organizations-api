import os
import sys

from sqlalchemy.orm import Session

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.models.building import Building
from app.models.activity import Activity
from app.models.organization import Organization
from app.models.organization_phone import OrganizationPhone

def seed_minimal(session: Session):
    """Build a small but representative dataset."""
    # Buildings
    b1 = Building(address="г. Москва, ул. Ленина 1, офис 3", latitude=55.7522, longitude=37.6156)
    b2 = Building(address="г. Москва, ул. Блюхера 32/1", latitude=55.7600, longitude=37.6200)
    session.add_all([b1, b2])
    session.flush()

    # Activities (3-level)
    food = Activity(name="Еда", parent_id=None, depth=1)
    meat = Activity(name="Мясная продукция", parent=food, depth=2)
    dairy = Activity(name="Молочная продукция", parent=food, depth=2)

    autos = Activity(name="Автомобили", parent_id=None, depth=1)
    cars = Activity(name="Легковые", parent=autos, depth=2)
    parts = Activity(name="Запчасти", parent=cars, depth=3)

    session.add_all([food, meat, dairy, autos, cars, parts])
    session.flush()

    # Organizations
    o1 = Organization(name="ООО Рога и Копыта", building_id=b2.id)
    o1.phones = [OrganizationPhone(phone="2-222-222"), OrganizationPhone(phone="8-923-666-13-13")]
    o1.activities = [meat, dairy]

    o2 = Organization(name="ИП Молочная Река", building_id=b1.id)
    o2.phones = [OrganizationPhone(phone="3-333-333")]
    o2.activities = [dairy]

    o3 = Organization(name="АвтоМир", building_id=b1.id)
    o3.phones = [OrganizationPhone(phone="+7 495 000-00-00")]
    o3.activities = [cars, parts]

    session.add_all([o1, o2, o3])
    session.commit()

    return {
        "buildings": {"b1": b1, "b2": b2},
        "activities": {"food": food, "meat": meat, "dairy": dairy, "autos": autos, "cars": cars, "parts": parts},
        "orgs": {"o1": o1, "o2": o2, "o3": o3},
    }
