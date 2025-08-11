from sqlalchemy import ForeignKey, Index, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class OrganizationPhone(Base):
    __tablename__ = "organization_phones"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    organization_id: Mapped[int] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False
    )
    phone: Mapped[str] = mapped_column(String(64), nullable=False)

    organization = relationship(
        "Organization", back_populates="phones", passive_deletes=True
    )

    __table_args__ = (Index("idx_orgphones_org", "organization_id"),)

    def __repr__(self) -> str:
        return f"<OrganizationPhone id={self.id} org_id={self.organization_id} phone={self.phone!r}>"
