"""add depth/latlon check constraints

Revision ID: f6fe29adb1e2
Revises: 9c1de40e5fbe
Create Date: 2025-08-08 12:44:43.132169

"""

from typing import Sequence, Union

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "f6fe29adb1e2"
down_revision: Union[str, None] = "9c1de40e5fbe"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Enforce activity depth in [1..3]
    op.create_check_constraint(
        "chk_activities_depth_between_1_and_3",
        "activities",
        "depth BETWEEN 1 AND 3",
    )

    # Enforce latitude/longitude ranges
    op.create_check_constraint(
        "chk_buildings_latitude_range",
        "buildings",
        "latitude BETWEEN -90 AND 90",
    )
    op.create_check_constraint(
        "chk_buildings_longitude_range",
        "buildings",
        "longitude BETWEEN -180 AND 180",
    )


def downgrade() -> None:
    # Drop constraints in reverse order
    op.drop_constraint("chk_buildings_longituderange", "buildings", type="check")
    op.drop_constraint("chk_buildings_latituderange", "buildings", type="check")
    op.drop_constraint(
        "chk_activities_depth_between_1_and3", "activities", type="check"
    )
