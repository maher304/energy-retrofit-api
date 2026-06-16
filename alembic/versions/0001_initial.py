"""initial schema with seed retrofits

Revision ID: 0001_initial
Revises:
Create Date: 2026-06-16
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "properties",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("address", sa.String(length=255), nullable=False),
        sa.Column("area_m2", sa.Float(), nullable=False),
        sa.Column("construction_year", sa.Integer(), nullable=False),
        sa.Column("energy_class", sa.String(length=2), nullable=False),
        sa.Column("annual_energy_consumption", sa.Float(), nullable=False),
        sa.Column("heating_type", sa.String(length=100), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
    )
    op.create_index("ix_properties_id", "properties", ["id"])
    op.create_index("ix_properties_address", "properties", ["address"])
    op.create_index("ix_properties_energy_class", "properties", ["energy_class"])

    op.create_table(
        "retrofits",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("cost", sa.Float(), nullable=False),
        sa.Column("energy_saving_percent", sa.Float(), nullable=False),
        sa.Column("carbon_reduction_percent", sa.Float(), nullable=False),
        sa.UniqueConstraint("name", name="uq_retrofits_name"),
    )
    op.create_index("ix_retrofits_id", "retrofits", ["id"])
    op.create_index("ix_retrofits_name", "retrofits", ["name"])

    op.create_table(
        "recommendations",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("property_id", sa.Integer(), sa.ForeignKey("properties.id", ondelete="CASCADE"), nullable=False),
        sa.Column("retrofit_id", sa.Integer(), sa.ForeignKey("retrofits.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("estimated_cost", sa.Float(), nullable=False),
        sa.Column("estimated_energy_saved", sa.Float(), nullable=False),
        sa.Column("estimated_money_saved", sa.Float(), nullable=False),
        sa.Column("carbon_reduction", sa.Float(), nullable=False),
        sa.Column("payback_years", sa.Float(), nullable=False),
        sa.UniqueConstraint("property_id", "retrofit_id", name="uq_recommendations_property_retrofit"),
    )
    op.create_index("ix_recommendations_id", "recommendations", ["id"])

    op.bulk_insert(
        sa.table(
            "retrofits",
            sa.column("name", sa.String()),
            sa.column("description", sa.Text()),
            sa.column("cost", sa.Float()),
            sa.column("energy_saving_percent", sa.Float()),
            sa.column("carbon_reduction_percent", sa.Float()),
        ),
        [
            {
                "name": "Wall insulation",
                "description": "Improve wall insulation to reduce heat loss.",
                "cost": 8000.0,
                "energy_saving_percent": 25.0,
                "carbon_reduction_percent": 20.0,
            },
            {
                "name": "Heat pump",
                "description": "Replace fossil heating with a high-efficiency heat pump.",
                "cost": 15000.0,
                "energy_saving_percent": 40.0,
                "carbon_reduction_percent": 35.0,
            },
            {
                "name": "Solar panels",
                "description": "Install rooftop photovoltaic panels.",
                "cost": 12000.0,
                "energy_saving_percent": 30.0,
                "carbon_reduction_percent": 25.0,
            },
            {
                "name": "Double-glazed windows",
                "description": "Upgrade windows for better thermal performance.",
                "cost": 6000.0,
                "energy_saving_percent": 15.0,
                "carbon_reduction_percent": 10.0,
            },
            {
                "name": "Roof insulation",
                "description": "Add insulation to reduce roof heat loss.",
                "cost": 5000.0,
                "energy_saving_percent": 18.0,
                "carbon_reduction_percent": 12.0,
            },
        ],
    )


def downgrade() -> None:
    op.drop_table("recommendations")
    op.drop_index("ix_retrofits_name", table_name="retrofits")
    op.drop_index("ix_retrofits_id", table_name="retrofits")
    op.drop_table("retrofits")
    op.drop_index("ix_properties_energy_class", table_name="properties")
    op.drop_index("ix_properties_address", table_name="properties")
    op.drop_index("ix_properties_id", table_name="properties")
    op.drop_table("properties")

