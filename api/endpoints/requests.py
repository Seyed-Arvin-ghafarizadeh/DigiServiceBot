"""Service request API endpoints."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database.database import get_db
from database.repositories import ServiceRequestRepository, UserRepository
from api.schemas import ServiceRequestResponse, ServiceRequestWithUser, ServiceRequestCreate

router = APIRouter(prefix="/requests", tags=["requests"])


@router.get("/", response_model=List[ServiceRequestResponse])
async def get_requests(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all service requests with pagination."""
    requests = ServiceRequestRepository.get_all(db, skip=skip, limit=limit)
    return requests


@router.get("/{request_id}", response_model=ServiceRequestWithUser)
async def get_request(request_id: int, db: Session = Depends(get_db)):
    """Get service request by ID with user information."""
    request = ServiceRequestRepository.get_by_id(db, request_id)
    if not request:
        raise HTTPException(status_code=404, detail="Service request not found")
    
    user = UserRepository.get_by_id(db, request.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Create response with user
    response = ServiceRequestWithUser(
        id=request.id,
        user_id=request.user_id,
        service_name=request.service_name,
        demands=request.demands,
        description=request.description,
        status=request.status,
        created_at=request.created_at,
        user=user
    )
    return response


@router.get("/user/{user_id}", response_model=List[ServiceRequestResponse])
async def get_user_requests(user_id: int, db: Session = Depends(get_db)):
    """Get all service requests for a specific user."""
    user = UserRepository.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    requests = ServiceRequestRepository.get_by_user_id(db, user_id)
    return requests


@router.post("/", response_model=ServiceRequestResponse)
async def create_request(request_data: ServiceRequestCreate, db: Session = Depends(get_db)):
    """Create a new service request (for future frontend use)."""
    # Verify user exists
    user = UserRepository.get_by_id(db, request_data.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Create request
    request = ServiceRequestRepository.create(
        db,
        user_id=request_data.user_id,
        service_name=request_data.service_name,
        demands=request_data.demands,
        description=request_data.description
    )
    return request

