from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.core.security import create_access_token, create_refresh_token

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    access = create_access_token({"sub": form_data.username, "role": "user"})
    refresh = create_refresh_token({"sub": form_data.username})

    return {
        "access_token": access,
        "refresh_token": refresh,
        "token_type": "bearer"
    }