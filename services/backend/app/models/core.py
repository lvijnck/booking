from __future__ import annotations

from datetime import datetime, date, time
from enum import Enum
from typing import List, Optional
from uuid import UUID, uuid4

from sqlmodel import SQLModel, Field, Relationship, Column, Index
from sqlalchemy import UniqueConstraint, ForeignKeyConstraint
from sqlalchemy.dialects.postgresql import TIMESTAMP as PG_TIMESTAMP

class BookingStatus(str, Enum):
    DRAFT = "DRAFT"
    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"


class Location(SQLModel, table=True):
    """
    Represents a physical venue/site where activities and resources exist.
    """
    id: Optional[int] = Field(default=None, primary_key=True)  # autoincrement

    name: str = Field(index=True, unique=True)
    street: str
    number: str

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, index=True)



# class Activity(SQLModel, table=True):
#     id: Optional[int] = Field(default=None, primary_key=True)
#     location_id: int = Field(foreign_key="location.id", index=True)


#     name: str = Field(index=True)
#     duration_min: int = Field(gt=0)
    
#     setup_buffer_min: int = Field(default=0, ge=0)
#     cleanup_buffer_min: int = Field(default=0, ge=0)

#     capacity: int = Field(default=1, ge=1)

#     # relationships
#     #opening_windows: List["ActivityOpeningWindow"] = Relationship(back_populates="activity")
#     # blackouts: List["ActivityBlackoutWindow"] = Relationship(back_populates="activity")
#     #resources: List["ActivityResourceRule"] = Relationship(back_populates="activity")
#     # booking_items: List["BookingItem"] = Relationship(back_populates="activity")
#     # location: Optional[Location] = Relationship(back_populates="activities")

#     created_at: datetime = Field(default_factory=datetime.utcnow)
#     updated_at: datetime = Field(default_factory=datetime.utcnow, index=True)

#     __table_args__ = (
#         UniqueConstraint("location_id", "name", name="uq_activity_location_name"),
#     )



# class Resource(SQLModel, table=True):
    
#     id: Optional[int] = Field(default=None, primary_key=True)  # autoincrement
#     location_id: int = Field(index=True)

#     label: str = Field(index=True)
#     quantity: int = Field(default=1, ge=1)

#     created_at: datetime = Field(default_factory=datetime.utcnow)
#     updated_at: datetime = Field(default_factory=datetime.utcnow, index=True)

#     __table_args__ = (
#         UniqueConstraint("location_id", "label", name="uq_resource_location_label"),
#     )


# class ActivityResourceRule(SQLModel, table=True):
#     id: Optional[int] = Field(default=None, primary_key=True)

#     activity_id: int = Field(index=True)
#     resource_id: int = Field(index=True)

#     units_per_booking: int = Field(default=1, ge=1)
#     units_per_person: Optional[int] = Field(default=None, ge=1)

#     activity: Optional[Activity] = Relationship(back_populates="resource_rules")
#     resource: Optional[Resource] = Relationship(back_populates="activity_rules")

#     __table_args__ = (
#         UniqueConstraint("activity_id", "resource_id", name="uq_rule_act_res_loc"),
#         Index("ix_rule_activity_loc", "activity_id"),
#         Index("ix_rule_resource_loc", "resource_id"),
#     )


# class ActivityOpeningWindow(SQLModel, table=True):
#     id: Optional[int] = Field(default=None, primary_key=True)

#     activity_id: int = Field(index=True)
#     activity: Optional[Activity] = Relationship(back_populates="opening_windows")

#     weekday: int = Field(ge=0, le=6, index=True)  # 0=Mon ... 6=Sun
#     start_local: time
#     end_local: time

#     valid_from: Optional[date] = None
#     valid_until: Optional[date] = None

#     __table_args__ = (
#         ForeignKeyConstraint(
#             ["activity_id"],
#             ["activity.id"],
#             name="fk_opening_activity_same_loc",
#             ondelete="CASCADE",
#         ),
#         Index("ix_act_opening_activity_weekday", "activity_id", "weekday"),
#     )


# class Booking(SQLModel, table=True):
#     id: Optional[int] = Field(default=None, primary_key=True)
#     location_id: int = Field(foreign_key="location.id", index=True)
#     location: Optional[Location] = Relationship(back_populates="bookings")

#     status: BookingStatus = Field(index=True)
#     party_size: int = Field(ge=1)

#     customer_name: Optional[str] = None
#     customer_email: Optional[str] = None
#     customer_phone: Optional[str] = None

#     total_price_cents: Optional[int] = Field(default=None, ge=0)
#     currency: Optional[str] = Field(default="EUR", max_length=3)

#     created_at: datetime = Field(default_factory=datetime.utcnow)
#     updated_at: datetime = Field(default_factory=datetime.utcnow, index=True)

#     items: List["BookingItem"] = Relationship(back_populates="booking")


# class BookingItem(SQLModel, table=True):
#     id: Optional[int] = Field(default=None, primary_key=True)

#     booking_id: int = Field(foreign_key="booking.id", index=True)
#     activity_id: int = Field(foreign_key="activity.id", index=True)

#     start_time: datetime = Field(nullable=False, index=True)
#     end_time: datetime = Field(nullable=False, index=True)

#     price_cents: Optional[int] = Field(default=None, ge=0)

#     booking: Optional[Booking] = Relationship(back_populates="items")
#     activity: Optional[Activity] = Relationship(back_populates="booking_items")
#     reservations: List["Reservation"] = Relationship(back_populates="booking_item")


# class Reservation(SQLModel, table=True):
#     id: Optional[int] = Field(default=None, primary_key=True)

#     booking_item_id: int = Field(foreign_key="bookingitem.id", index=True)
#     resource_id: int = Field(foreign_key="resource.id", index=True)

#     start_time: datetime = Field(nullable=False, index=True)
#     end_time: datetime = Field(nullable=False, index=True)

#     units: int = Field(default=1, ge=1)

#     booking_item: Optional[BookingItem] = Relationship(back_populates="reservations")
#     resource: Optional[Resource] = Relationship(back_populates="reservations")