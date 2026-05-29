from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordBearer

from app.schemas.user import (
    UserRegister,
    UserLogin
)

from app.database.mongodb import db

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


# --------------------------
# Register
# --------------------------
@router.post("/register")
async def register(user: UserRegister):

    existing_user = await db.users.find_one(
        {
            "email": user.email
        }
    )

    if existing_user:
        return {
            "message": "Email already exists"
        }

    hashed_password = hash_password(
        user.password
    )

    await db.users.insert_one(
        {
            "username": user.username,
            "email": user.email,
            "password": hashed_password
        }
    )

    return {
        "message": "User Registered"
    }


# --------------------------
# Login
# --------------------------
@router.post("/login")
async def login(user: UserLogin):

    db_user = await db.users.find_one(
        {
            "email": user.email
        }
    )

    if not db_user:
        return {
            "message": "Invalid Credentials"
        }

    if not verify_password(
        user.password,
        db_user["password"]
    ):
        return {
            "message": "Invalid Credentials"
        }

    token = create_access_token(
        {
            "sub": db_user["email"]
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# --------------------------
# Protected Route
# --------------------------
@router.get("/me")
async def get_me(
    token: str = Depends(oauth2_scheme)
):

    return {
        "message": "Protected Route Working",
        "token": token
    }