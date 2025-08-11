from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.activity import Activity


class ActivityService:
    def __init__(self, max_depth: int | None = None):
        self.max_depth = max_depth or int(settings.max_activity_depth)

    def get_descendant_ids(
        self, session: Session, root_id: int, include_root: bool = True
    ) -> list[int]:
        to_visit = [(root_id, 0)]
        seen: set[int] = set()
        result: list[int] = []

        while to_visit:
            node_id, depth = to_visit.pop(0)
            if node_id in seen:
                continue
            seen.add(node_id)
            if include_root or depth > 0:
                result.append(node_id)
            if depth < self.max_depth - 1:
                children = session.scalars(
                    select(Activity.id).where(Activity.parent_id == node_id)
                ).all()
                to_visit.extend((cid, depth + 1) for cid in children)

        return result
