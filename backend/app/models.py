from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    String,
    Text,
    Integer,
    DateTime,
    ForeignKey,
    CheckConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Campaign(Base):
    __tablename__ = "campaigns"

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )

    name: Mapped[str] = mapped_column(String(150))

    product: Mapped[str] = mapped_column(String(200))

    objective: Mapped[str] = mapped_column(Text)

    product_details: Mapped[str | None] = mapped_column(Text)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    variants: Mapped[list["CampaignVariant"]] = relationship(
        back_populates="campaign",
        cascade="all, delete-orphan"
    )

class CampaignVariant(Base):
    __tablename__ = "campaign_variants"

    __table_args__ = (
        CheckConstraint(
            "duration_seconds > 0",
            name="positive_duration"
        ),
    )

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )

    campaign_id: Mapped[UUID] = mapped_column(
        ForeignKey("campaigns.id"),
        index=True
    )

    name: Mapped[str] = mapped_column(String(150))

    target_audience: Mapped[str] = mapped_column(Text)

    language: Mapped[str] = mapped_column(String(50))

    tone: Mapped[str] = mapped_column(String(100))

    output_format: Mapped[str] = mapped_column(String(100))

    duration_seconds: Mapped[int] = mapped_column(Integer)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    campaign: Mapped["Campaign"] = relationship(
        back_populates="variants"
    )