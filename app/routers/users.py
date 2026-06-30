from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app import crud, schemas
from app.database import get_db

router = APIRouter(
    prefix="/api/users",
    tags=["Users"]
)

# CREATE - Add new user
@router.post(
    "/",
    response_model=schemas.UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user",
    description="Create a new user with name, email, and age"
)
async def create_user(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    # Check if user with this email already exists
    existing_user = crud.get_user_by_email(db, user.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this email already exists"
        )
    
    return crud.create_user(db=db, user=user)

# READ - Get all users with pagination
@router.get(
    "/",
    response_model=List[schemas.UserResponse],
    summary="Get all users",
    description="Get a list of all users with pagination"
)
async def get_users(
    skip: int = Query(0, ge=0, description="Number of users to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Number of users to return"),
    db: Session = Depends(get_db)
):
    users = crud.get_users(db, skip=skip, limit=limit)
    return users

# READ - Get single user by ID
@router.get(
    "/{user_id}",
    response_model=schemas.UserResponse,
    summary="Get user by ID",
    description="Get a single user by their ID"
)
async def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found"
        )
    return user

# UPDATE - Update user
@router.put(
    "/{user_id}",
    response_model=schemas.UserResponse,
    summary="Update user",
    description="Update an existing user's information"
)
async def update_user(
    user_id: int,
    user_update: schemas.UserUpdate,
    db: Session = Depends(get_db)
):
    # Check if user exists
    existing_user = crud.get_user(db, user_id)
    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found"
        )
    
    # If updating email, check if new email already exists
    if user_update.email:
        user_with_email = crud.get_user_by_email(db, user_update.email)
        if user_with_email and user_with_email.id != user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered to another user"
            )
    
    updated_user = crud.update_user(db, user_id, user_update)
    return updated_user

# DELETE - Delete user
@router.delete(
    "/{user_id}",
    response_model=schemas.DeleteResponse,
    summary="Delete user",
    description="Delete a user by their ID"
)
async def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    # Get user before deletion for response
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found"
        )
    
    deleted_user = crud.delete_user(db, user_id)
    
    return schemas.DeleteResponse(
        message=f"User with ID {user_id} deleted successfully",
        deleted_user=deleted_user
    )

# SEARCH - Search users
@router.get(
    "/search/",
    response_model=List[schemas.UserResponse],
    summary="Search users",
    description="Search for users by name or email"
)
async def search_users(
    q: str = Query(..., min_length=1, description="Search query"),
    db: Session = Depends(get_db)
):
    users = crud.search_users(db, q)
    if not users:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No users found matching the search criteria"
        )
    return users