from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import (
    get_activity_service,
    get_organization_service,
    get_session,
    require_api_key,
)
from app.models.activity import Activity
from app.schemas.organization import OrganizationOut
from app.services.activity import ActivityService
from app.services.organization import OrganizationService

router = APIRouter(
    prefix="/activities",
    tags=["activities"],
    dependencies=[Depends(require_api_key)],
)


@router.get("/{activity_id}/organizations", response_model=list[OrganizationOut])
def orgs_by_activity(
    activity_id: int,
    include_descendants: bool = Query(False),
    session: Session = Depends(get_session),
    activity_service: ActivityService = Depends(get_activity_service),
    organization_service: OrganizationService = Depends(get_organization_service),
):
    a = session.get(Activity, activity_id)
    if not a:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Activity not found"
        )

    if include_descendants:
        ids = list(
            set(
                activity_service.get_descendant_ids(
                    session, activity_id, include_root=True
                )
            )
        )
    else:
        ids = [activity_id]

    return organization_service.list_by_activity_ids(session, ids)
