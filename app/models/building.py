from sqlalchemy import Float, Index, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Building(Base):
    __tablename__ = "buildings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    address: Mapped[str] = mapped_column(String(512), nullable=False)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)

    organizations = relationship("Organization", back_populates="building")

    __table_args__ = (Index("idx_buildings_lat_lon", "latitude", "longitude"),)

    def __repr__(self) -> str:
        return f"<Building id={self.id} address={self.address!r} lat={self.latitude} lon={self.longitude}>"
