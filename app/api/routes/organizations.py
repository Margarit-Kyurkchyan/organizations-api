from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_organization_service, get_session, require_api_key
from app.schemas.organization import OrganizationOut
from app.services.organization import OrganizationService

router = APIRouter(
    prefix="/organizations",
    tags=["organizations"],
    dependencies=[Depends(require_api_key)],
)


@router.get("/near", response_model=list[OrganizationOut])
def near(
    lat: float,
    lon: float,
    radius_km: float = Query(1.0, gt=0),
    session: Session = Depends(get_session),
    organization_service: OrganizationService = Depends(get_organization_service),
):
    return organization_service.list_near_point(session, lat, lon, radius_km)


@router.get("/within", response_model=list[OrganizationOut])
def within(
    min_lat: float,
    max_lat: float,
    min_lon: float,
    max_lon: float,
    session: Session = Depends(get_session),
    organization_service: OrganizationService = Depends(get_organization_service),
):
    if min_lat > max_lat or min_lon > max_lon:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid rectangle bounds"
        )
    return organization_service.list_within_rectangle(
        session, min_lat, max_lat, min_lon, max_lon
    )


@router.get("/{org_id}", response_model=OrganizationOut)
def get_org(
    org_id: int,
    session: Session = Depends(get_session),
    organization_service: OrganizationService = Depends(get_organization_service),
):
    org = organization_service.get_by_id(session, org_id)
    if not org:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Organization not found"
        )
    return org
