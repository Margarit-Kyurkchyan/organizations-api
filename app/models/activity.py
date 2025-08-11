from typing import Optional

from sqlalchemy import ForeignKey, Index, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Activity(Base):
    __tablename__ = "activities"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    parent_id: Mapped[int | None] = mapped_column(
        ForeignKey("activities.id"), nullable=True
    )
    depth: Mapped[int] = mapped_column(Integer, nullable=False, default=1)

    parent: Mapped[Optional["Activity"]] = relationship(
        "Activity", remote_side="Activity.id", backref="children"
    )

    __table_args__ = (
        UniqueConstraint("parent_id", "name", name="uq_activity_sibling_name"),
        Index("idx_activities_parent", "parent_id"),
    )

    def __repr__(self) -> str:
        return f"<Activity id={self.id} name={self.name!r} depth={self.depth} parent_id={self.parent_id}>"
