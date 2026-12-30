"""Les tables de la base de données (voir docs/PRD.md, section 7)."""
from datetime import date, datetime

from sqlalchemy import CheckConstraint, Date, DateTime, ForeignKey, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    activities: Mapped[list["Activity"]] = relationship(back_populates="user")
    entries: Mapped[list["DayEntry"]] = relationship(back_populates="user")


class Activity(Base):
    """Une activité que l'utilisateur peut cocher : « sport », « scroll »…"""

    __tablename__ = "activities"
    __table_args__ = (UniqueConstraint("user_id", "name"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    name: Mapped[str] = mapped_column(String(50))

    user: Mapped[User] = relationship(back_populates="activities")


class DayEntry(Base):
    """Le bilan du soir : un seul par jour et par utilisateur."""

    __tablename__ = "day_entries"
    __table_args__ = (
        UniqueConstraint("user_id", "date"),
        CheckConstraint("mood BETWEEN 1 AND 5", name="mood_range"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    date: Mapped[date] = mapped_column(Date)
    summary: Mapped[str] = mapped_column(String(280), default="")
    mood: Mapped[int]
    screen_time_minutes: Mapped[int | None]
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())

    user: Mapped[User] = relationship(back_populates="entries")
    activities: Mapped[list["EntryActivity"]] = relationship(cascade="all, delete-orphan")


class EntryActivity(Base):
    """Lien entre un bilan et une activité, avec « choisie » ou « subie »."""

    __tablename__ = "entry_activities"
    __table_args__ = (CheckConstraint("kind IN ('chosen', 'endured')", name="kind_values"),)

    entry_id: Mapped[int] = mapped_column(ForeignKey("day_entries.id"), primary_key=True)
    activity_id: Mapped[int] = mapped_column(ForeignKey("activities.id"), primary_key=True)
    kind: Mapped[str] = mapped_column(String(10))
