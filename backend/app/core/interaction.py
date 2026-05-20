# backend/app/models/interaction.py

import uuid
from datetime import datetime, date

from sqlalchemy import (
    String,
    Text,
    Date,
    DateTime,
    Enum as SAEnum,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Interaction(Base):
    """
    Represents a single CRM interaction logged by a field rep.

    Can be created via:
    - Structured form (interaction_type = "form")
    - AI chat extraction (interaction_type = "ai_chat")
    """

    __tablename__ = "interactions"

    # --- Identity ---
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True,
    )

    # --- Core CRM fields ---
    doctor_name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    
    product_discussed: Mapped[str | None] = mapped_column(String(255), nullable=True)
    
    summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    
    follow_up_date: Mapped[date | None] = mapped_column(Date, nullable=True)

    interest_level: Mapped[str | None] = mapped_column(
        SAEnum(
            "Very Interested",
            "Interested",
            "Neutral",
            "Not Interested",
            name="interest_level_enum",
        ),
        nullable=True,
    )

    # --- Metadata ---
    interaction_type: Mapped[str] = mapped_column(
        SAEnum("form", "ai_chat", name="interaction_type_enum"),
        nullable=False,
        default="form",
    )

    # Raw AI input — stored for debugging and audit trail
    raw_ai_input: Mapped[str | None] = mapped_column(Text, nullable=True)

    rep_name: Mapped[str | None] = mapped_column(String(255), nullable=True)

    # --- Timestamps (set by DB server, not app) ---
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    def __repr__(self) -> str:
        return (
            f"<Interaction id={self.id} "
            f"doctor={self.doctor_name!r} "
            f"type={self.interaction_type!r}>"
        )