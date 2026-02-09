from fastapi import FastAPI
from app.api import auth

app = FastAPI(title="Anime Recommender API")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
