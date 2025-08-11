from fastapi import Depends, Request
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.core.security import api_key_guard
from app.services.activity import ActivityService
from app.services.building import BuildingService
from app.services.organization import OrganizationService
from app.services.search import SearchService


def get_session() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def require_api_key(_: bool = Depends(api_key_guard)):
    return True


def get_building_service(request: Request) -> BuildingService:
    return request.app.state.building_service


def get_activity_service(request: Request) -> ActivityService:
    return request.app.state.activity_service


def get_organization_service(request: Request) -> OrganizationService:
    return request.app.state.organization_service


def get_search_service(request: Request) -> SearchService:
    return request.app.state.search_service
