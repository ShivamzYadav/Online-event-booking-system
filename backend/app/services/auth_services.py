# backend/app/services/auth_service.py

from fastapi import HTTPException, status
from datetime import timedelta
from app.models.user_models import UserModel
from app.schemas.user_schemas import UserRegister, UserLogin
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)
from app.core.constants import ACCESS_TOKEN_EXPIRE_MINUTES


class AuthService:

    # -----------------------------
    # Register User
    # -----------------------------
    @staticmethod
    async def register(user_data: UserRegister):

        # Check if email already exists
        existing_user = await UserModel.get_by_email(user_data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )

        # Hash password
        hashed_pwd = hash_password(user_data.password)

        user_dict = user_data.model_dump()
        user_dict["password"] = hashed_pwd

        user_id = await UserModel.create_user(user_dict)
        
        # Get the created user to return with token
        user = await UserModel.get_by_id(user_id)
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to retrieve user after creation"
            )
        
        # Create JWT token for immediate login
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        token = create_access_token(
            data={
                "sub": str(user.get("_id")),
                "role": user.get("role"),
                "email": user.get("email")
            },
            expires_delta=access_token_expires
        )

        return {
            "access_token": token,
            "token_type": "bearer",
            "user": {
                "id": str(user.get("_id")),
                "name": user.get("name"),
                "email": user.get("email"),
                "role": user.get("role")
            }
        }

    # -----------------------------
    # Login User
    # -----------------------------
    @staticmethod
    async def login(login_data: UserLogin):

        user = await UserModel.get_by_email(login_data.email)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        # Verify password
        if not verify_password(login_data.password, user["password"]):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        # Create JWT token
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

        token = create_access_token(
            data={
                "sub": str(user.get("_id")),
                "role": user.get("role"),
                "email": user.get("email")
            },
            expires_delta=access_token_expires
        )

        return {
            "access_token": token,
            "token_type": "bearer",
            "user": {
                "id": str(user.get("_id")),
                "name": user.get("name"),
                "email": user.get("email"),
                "role": user.get("role"),
                "is_active": user.get("is_active")
            }
        }