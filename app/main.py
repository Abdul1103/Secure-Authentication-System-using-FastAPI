from fastapi import FastAPI
from app.api import auth, users

app = FastAPI(title="OAuth2 Auth System")

app.include_router(auth.router)
app.include_router(users.router)