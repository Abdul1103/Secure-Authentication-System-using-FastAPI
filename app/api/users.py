from fastapi import APIRouter, Depends, HTTPException
from app.core.security import create_access_token

router = APIRouter(prefix="/users", tags=["Users"])

def get_current_user():
    return {"role": "admin"}

@router.get("/admin")
def admin_route(user=Depends(get_current_user)):
    if user["role"] != "admin":
        raise HTTPException(status_code=403)
    return {"msg": "Admin access granted"}