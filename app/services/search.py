from sqlalchemy.orm import Session

from app.services.activity import ActivityService
from app.services.organization import OrganizationService


class SearchService:
    def __init__(
        self,
        activity_service: ActivityService,
        organization_service: OrganizationService,
    ):
        self.activity_service = activity_service
        self.organization_service = organization_service

    def search_orgs_by_name(self, session: Session, name: str):
        return self.organization_service.search_by_name(session, name)

    def search_orgs_by_activity(
        self, session: Session, activity_id: int, include_descendants: bool = True
    ):
        if include_descendants:
            ids = self.activity_service.get_descendant_ids(
                session, activity_id, include_root=True
            )
        else:
            ids = [activity_id]
        return self.organization_service.list_by_activity_ids(session, ids)
