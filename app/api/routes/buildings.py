from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import (
    get_building_service,
    get_organization_service,
    get_session,
    require_api_key,
)
from app.schemas.building import BuildingBase
from app.schemas.organization import OrganizationOut
from app.services.building import BuildingService
from app.services.organization import OrganizationService

router = APIRouter(
    prefix="/buildings",
    tags=["buildings"],
    dependencies=[Depends(require_api_key)],
)


@router.get("/", response_model=list[BuildingBase])
def list_buildings(
    session: Session = Depends(get_session),
    building_service: BuildingService = Depends(get_building_service),
):
    return building_service.list_buildings(session)


@router.get("/{building_id}/organizations", response_model=list[OrganizationOut])
def orgs_in_building(
    building_id: int,
    session: Session = Depends(get_session),
    building_service: BuildingService = Depends(get_building_service),
    organization_service: OrganizationService = Depends(get_organization_service),
):
    b = building_service.get_building(session, building_id)
    if not b:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Building not found"
        )
    return organization_service.list_by_building(session, building_id)
