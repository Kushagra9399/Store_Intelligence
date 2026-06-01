# app/models.py

from datetime import datetime
from enum import Enum
from typing import Optional, Dict, Any

from pydantic import BaseModel, Field
from sqlalchemy import (
    Column,
    String,
    Boolean,
    Float,
    Integer,
    DateTime,
    JSON,
)

from sqlalchemy.orm import declarative_base


Base = declarative_base()


# ==========================================================
# EVENT TYPES
# ==========================================================

class EventType(str, Enum):
    ENTRY = "ENTRY"
    EXIT = "EXIT"

    ZONE_ENTER = "ZONE_ENTER"
    ZONE_EXIT = "ZONE_EXIT"

    ZONE_DWELL = "ZONE_DWELL"

    BILLING_QUEUE_JOIN = "BILLING_QUEUE_JOIN"
    BILLING_QUEUE_ABANDON = "BILLING_QUEUE_ABANDON"

    REENTRY = "REENTRY"


# ==========================================================
# API EVENT MODEL
# ==========================================================

class Event(BaseModel):
    event_id: str

    store_id: str
    camera_id: str

    visitor_id: str

    event_type: EventType

    timestamp: datetime

    zone_id: Optional[str] = None

    dwell_ms: int = 0

    is_staff: bool = False

    confidence: float = Field(
        ge=0.0,
        le=1.0
    )

    metadata: Dict[str, Any] = {}

    class Config:
        from_attributes = True


# ==========================================================
# INGEST RESPONSE
# ==========================================================

class IngestResult(BaseModel):
    accepted: int
    duplicates: int
    rejected: int


# ==========================================================
# DATABASE EVENT TABLE
# ==========================================================

class EventRecord(Base):

    __tablename__ = "events"

    event_id = Column(
        String,
        primary_key=True
    )

    store_id = Column(
        String,
        nullable=False,
        index=True
    )

    camera_id = Column(
        String,
        nullable=False
    )

    visitor_id = Column(
        String,
        nullable=False,
        index=True
    )

    event_type = Column(
        String,
        nullable=False
    )

    timestamp = Column(
        DateTime,
        nullable=False,
        index=True
    )

    zone_id = Column(
        String,
        nullable=True
    )

    dwell_ms = Column(
        Integer,
        default=0
    )

    is_staff = Column(
        Boolean,
        default=False,
        index=True
    )

    confidence = Column(
        Float,
        nullable=False
    )

    metadata_json = Column(
        JSON,
        nullable=True
    )


# ==========================================================
# SESSION TABLE
# ==========================================================

class SessionRecord(Base):

    __tablename__ = "sessions"

    visitor_id = Column(
        String,
        primary_key=True
    )

    store_id = Column(
        String,
        nullable=False,
        index=True
    )

    session_start = Column(
        DateTime,
        nullable=False
    )

    session_end = Column(
        DateTime,
        nullable=True
    )

    converted = Column(
        Boolean,
        default=False
    )

    is_staff = Column(
        Boolean,
        default=False
    )

    reentered = Column(
        Boolean,
        default=False
    )


# ==========================================================
# POS TABLE
# ==========================================================

class TransactionRecord(Base):

    __tablename__ = "transactions"

    transaction_id = Column(
        String,
        primary_key=True
    )

    store_id = Column(
        String,
        nullable=False,
        index=True
    )

    timestamp = Column(
        DateTime,
        nullable=False
    )

    basket_value = Column(
        Float,
        nullable=False
    )