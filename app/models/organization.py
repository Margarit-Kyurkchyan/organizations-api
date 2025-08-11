from sqlalchemy import Column, ForeignKey, Index, Integer, String, Table, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

organization_activity = Table(
    "organization_activity",
    Base.metadata,
    Column(
        "organization_id",
        ForeignKey("organizations.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    Column(
        "activity_id",
        ForeignKey("activities.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    Index("idx_orgact_activity", "activity_id"),
    Index("idx_orgact_organization", "organization_id"),
)


class Organization(Base):
    __tablename__ = "organizations"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    building_id: Mapped[int] = mapped_column(
        ForeignKey("buildings.id", ondelete="RESTRICT"), nullable=False
    )

    building = relationship("Building", back_populates="organizations")
    phones = relationship(
        "app.models.organization_phone.OrganizationPhone",
        back_populates="organization",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    activities = relationship(
        "Activity", secondary=organization_activity, backref="organizations"
    )

    __table_args__ = (Index("idx_org_name_lower", func.lower(name)),)

    def __repr__(self) -> str:
        return f"<Organization id={self.id} name={self.name!r} building_id={self.building_id}>"
