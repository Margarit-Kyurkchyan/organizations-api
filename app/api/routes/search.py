from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.deps import get_search_service, get_session, require_api_key
from app.schemas.organization import OrganizationOut
from app.services.search import SearchService

router = APIRouter(
    prefix="/search",
    tags=["search"],
    dependencies=[Depends(require_api_key)],
)


@router.get("/organizations", response_model=list[OrganizationOut])
def search_orgs(
    name: str = Query(..., min_length=1),
    session: Session = Depends(get_session),
    search_service: SearchService = Depends(get_search_service),
):
    return search_service.search_orgs_by_name(session, name)


@router.get("/organizations/by-activity", response_model=list[OrganizationOut])
def search_by_activity(
    activity_id: int,
    include_descendants: bool = True,
    session: Session = Depends(get_session),
    search_service: SearchService = Depends(get_search_service),
):
    return search_service.search_orgs_by_activity(
        session, activity_id, include_descendants
    )
