"""Pydantic schemas for API responses."""
from pydantic import BaseModel, field_serializer
from typing import Optional, List
from datetime import datetime

from database.models import UserType


class UserBase(BaseModel):
    """Base user schema."""
    telegram_id: int
    username: Optional[str] = None
    phone_number: Optional[str] = None
    occupation: Optional[str] = None
    user_type: Optional[UserType] = None
    
    @field_serializer('user_type')
    def serialize_user_type(self, user_type: Optional[UserType]) -> Optional[str]:
        """Serialize UserType enum to string."""
        return user_type.value if user_type else None


class UserCreate(UserBase):
    """Schema for creating a user."""
    pass


class UserResponse(UserBase):
    """Schema for user response."""
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class ServiceRequestBase(BaseModel):
    """Base service request schema."""
    service_name: str
    demands: str
    description: Optional[str] = None


class ServiceRequestCreate(ServiceRequestBase):
    """Schema for creating a service request."""
    user_id: int


class ServiceRequestResponse(ServiceRequestBase):
    """Schema for service request response."""
    id: int
    user_id: int
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class ServiceRequestWithUser(ServiceRequestResponse):
    """Service request with user information."""
    user: UserResponse

