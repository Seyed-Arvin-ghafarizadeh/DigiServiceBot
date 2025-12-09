"""Database models for User and ServiceRequest."""
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

from database.base import Base


class UserType(enum.Enum):
    """User type enumeration."""
    PERSON = "person"
    ORGANIZATION = "organization"


class User(Base):
    """User model storing customer information."""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(Integer, unique=True, index=True, nullable=False)
    username = Column(String(255), nullable=True)
    phone_number = Column(String(20), nullable=True)
    occupation = Column(String(255), nullable=True)
    user_type = Column(Enum(UserType), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    service_requests = relationship("ServiceRequest", back_populates="user", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<User(id={self.id}, telegram_id={self.telegram_id}, username={self.username})>"


class ServiceRequest(Base):
    """Service request model storing customer service inquiries."""
    __tablename__ = "service_requests"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    service_name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)  # Service description shown to user
    demands = Column(Text, nullable=False)  # User's demands and concerns
    status = Column(String(50), default="pending")  # pending, contacted, completed, cancelled
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    user = relationship("User", back_populates="service_requests")
    
    def __repr__(self):
        return f"<ServiceRequest(id={self.id}, service_name={self.service_name}, status={self.status})>"

