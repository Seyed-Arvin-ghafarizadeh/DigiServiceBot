"""Repository pattern for database access."""
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime

from database.models import User, ServiceRequest, UserType


class UserRepository:
    """Repository for User model operations."""
    
    @staticmethod
    def get_by_telegram_id(db: Session, telegram_id: int) -> Optional[User]:
        """Get user by Telegram ID."""
        return db.query(User).filter(User.telegram_id == telegram_id).first()
    
    @staticmethod
    def create(db: Session, telegram_id: int, username: Optional[str] = None) -> User:
        """Create a new user."""
        user = User(telegram_id=telegram_id, username=username)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def update(db: Session, user: User, **kwargs) -> User:
        """Update user fields."""
        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
        """Get all users with pagination."""
        return db.query(User).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_by_id(db: Session, user_id: int) -> Optional[User]:
        """Get user by ID."""
        return db.query(User).filter(User.id == user_id).first()


class ServiceRequestRepository:
    """Repository for ServiceRequest model operations."""
    
    @staticmethod
    def create(
        db: Session,
        user_id: int,
        service_name: str,
        demands: str,
        description: Optional[str] = None
    ) -> ServiceRequest:
        """Create a new service request."""
        request = ServiceRequest(
            user_id=user_id,
            service_name=service_name,
            demands=demands,
            description=description,
            status="pending"
        )
        db.add(request)
        db.commit()
        db.refresh(request)
        return request
    
    @staticmethod
    def get_by_id(db: Session, request_id: int) -> Optional[ServiceRequest]:
        """Get service request by ID."""
        return db.query(ServiceRequest).filter(ServiceRequest.id == request_id).first()
    
    @staticmethod
    def get_by_user_id(db: Session, user_id: int) -> List[ServiceRequest]:
        """Get all service requests for a user."""
        return db.query(ServiceRequest).filter(ServiceRequest.user_id == user_id).all()
    
    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 100) -> List[ServiceRequest]:
        """Get all service requests with pagination."""
        return db.query(ServiceRequest).offset(skip).limit(limit).all()
    
    @staticmethod
    def update_status(db: Session, request: ServiceRequest, status: str) -> ServiceRequest:
        """Update request status."""
        request.status = status
        db.commit()
        db.refresh(request)
        return request

