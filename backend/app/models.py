from datetime import datetime

from sqlalchemy import DateTime, Integer, UnicodeText, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import NVARCHAR

from .database import Base


class TrainCard(Base):
    __tablename__ = "TrainCards"
    __table_args__ = {"schema": "dbo"}

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    train_number: Mapped[str] = mapped_column(NVARCHAR(20), nullable=False)
    train_name: Mapped[str | None] = mapped_column(NVARCHAR(100), nullable=True)
    direction: Mapped[str] = mapped_column(NVARCHAR(20), nullable=False)
    origin_station: Mapped[str] = mapped_column(NVARCHAR(120), nullable=False)
    destination_station: Mapped[str] = mapped_column(NVARCHAR(120), nullable=False)
    intermediate_stations: Mapped[str | None] = mapped_column(UnicodeText, nullable=True)
    scheduled_time: Mapped[datetime] = mapped_column(DateTime(timezone=False), nullable=False)
    actual_time: Mapped[datetime | None] = mapped_column(DateTime(timezone=False), nullable=True)
    platform: Mapped[str | None] = mapped_column(NVARCHAR(20), nullable=True)
    track_number: Mapped[str | None] = mapped_column(NVARCHAR(20), nullable=True)
    status: Mapped[str] = mapped_column(NVARCHAR(40), nullable=False, default="по расписанию")
    train_type: Mapped[str | None] = mapped_column(NVARCHAR(80), nullable=True)
    carrier: Mapped[str | None] = mapped_column(NVARCHAR(120), nullable=True)
    notes: Mapped[str | None] = mapped_column(NVARCHAR(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=False), server_default=func.sysdatetime())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        server_default=func.sysdatetime(),
        onupdate=func.sysdatetime(),
    )
