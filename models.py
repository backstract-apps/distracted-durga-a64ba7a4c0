from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String, nullable=True)
    password = Column(String, nullable=True)
    role = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text("now()"))


class ElectionModels(Base):
    __tablename__ = "election_models"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    model_name = Column(String, nullable=True)
    config_settings = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text("now()"))


class ModelSnapshots(Base):
    __tablename__ = "model_snapshots"

    model_id = Column(Integer, primary_key=True)
    jurisdiction_id = Column(Integer, primary_key=True)
    projected_winner = Column(String, nullable=True)
    confidence_score = Column(Float, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text("now()"))


class Jurisdictions(Base):
    __tablename__ = "jurisdictions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=True)
    electoral_votes = Column(Integer, nullable=True)
    historical_lean = Column(Float, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text("now()"))


class Polls(Base):
    __tablename__ = "polls"

    id = Column(Integer, primary_key=True, autoincrement=True)
    jurisdiction_id = Column(Integer, nullable=True)
    source_name = Column(String, nullable=True)
    value_candidate_a = Column(Float, nullable=True)
    value_candidate_b = Column(Float, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text("now()"))


